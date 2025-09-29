// src/screens/WorkoutScreen.tsx
import React, { useEffect } from 'react';
import { View, Text, TouchableOpacity, TextInput, ScrollView } from 'react-native';
import { Dropdown } from 'react-native-element-dropdown';
import useWorkoutStore from '../../utils/store/useWorkoutStore';

const WorkoutScreen = () => {
  const {
    selectedTemplate,
    exercises,
    workoutStarted,
    selectedExercise,
    templates,
    availableExercises,
    fetchExercises,
    fetchTemplates,
    handleTemplateSelect,
    setWorkoutStarted,
    setSelectedExercise,
    addExercise,
    addSet,
    updateSet,
    removeExercise,
    finishWorkout,
    resetWorkout
  } = useWorkoutStore();

  useEffect(() => {
    fetchExercises();
    fetchTemplates();
  }, []);

  const exerciseOptions = availableExercises.map(exercise => ({
    label: `${exercise.name} (${exercise.equipment})`,
    value: exercise.id.toString(),
    equipment: exercise.equipment
  }));

  return (
    <ScrollView className="flex-1 bg-white">
      <View className="p-4">
        {!workoutStarted ? (
          <View>
            <Text className="text-xl font-bold mb-4">Select Workout Template</Text>
            <Dropdown
              data={templates.map(template => ({ label: template.name, value: template.id.toString() }))}
              labelField="label"
              valueField="value"
              placeholder="Select Template"
              value={selectedTemplate}
              onChange={item => handleTemplateSelect(item.value)}
              className="border border-gray-300 rounded-md p-2 mb-4"
            />
            
            {selectedTemplate && (
              <View>
                <Text className="text-lg font-semibold mb-2">Exercises in template:</Text>
                {exercises.map((exercise, index) => (
                  <Text key={index} className="mb-1">• {exercise.name} ({exercise.equipment})</Text>
                ))}
                
                <TouchableOpacity 
                  onPress={() => setWorkoutStarted(true)}
                  className="bg-green-500 p-3 rounded-md mt-4"
                >
                  <Text className="text-white text-center">Start Workout</Text>
                </TouchableOpacity>
              </View>
            )}
          </View>
        ) : (
          <View>
            <View className="flex-row justify-between items-center mb-4">
              <Text className="text-xl font-bold">Current Workout</Text>
              <TouchableOpacity onPress={finishWorkout}>
                <Text className="text-blue-500 font-semibold">FINISH</Text>
              </TouchableOpacity>
            </View>

            <Dropdown
              data={exerciseOptions}
              labelField="label"
              valueField="value"
              placeholder="Add Exercise"
              value={selectedExercise}
              onChange={item => setSelectedExercise(item.value)}
              className="border border-gray-300 rounded-md p-2 mb-4"
            />
            
            <TouchableOpacity 
              onPress={addExercise}
              className="bg-blue-500 p-3 rounded-md mb-4"
            >
              <Text className="text-white text-center">Add Exercise</Text>
            </TouchableOpacity>

            {exercises.map((exercise, exerciseIndex) => (
              <View key={exerciseIndex} className="mb-6">
                <View className="flex-row justify-between items-center mb-2">
                  <Text className="text-lg font-bold">{exercise.name} ({exercise.equipment})</Text>
                  <TouchableOpacity onPress={() => removeExercise(exerciseIndex)}>
                    <Text className="text-red-500">Remove</Text>
                  </TouchableOpacity>
                </View>

                <View className="mb-2">
                  <View className="flex-row justify-between mb-2">
                    <Text className="w-10">SET</Text>
                    <Text className="w-24">PREVIOUS</Text>
                    <Text className="w-16">KG</Text>
                    <Text className="w-16">REPS</Text>
                    <Text className="w-20">CONFIRM</Text>
                  </View>

                  {exercise.sets.map((set, setIndex) => (
                    <View key={setIndex} className="flex-row justify-between items-center mb-2">
                      <Text className="w-10">{setIndex + 1}</Text>
                      <Text className="w-24">{set.previous || '-'}</Text>
                      <TextInput
                        value={set.kg}
                        onChangeText={(value) => updateSet(exerciseIndex, setIndex, 'kg', value)}
                        className="border w-16 p-1 text-center"
                        keyboardType="numeric"
                      />
                      <TextInput
                        value={set.reps}
                        onChangeText={(value) => updateSet(exerciseIndex, setIndex, 'reps', value)}
                        className="border w-16 p-1 text-center"
                        keyboardType="numeric"
                      />
                      <TouchableOpacity 
                        onPress={() => updateSet(exerciseIndex, setIndex, 'confirmed', !set.confirmed)}
                        className="w-20"
                      >
                        <Text className={set.confirmed ? "text-green-500" : "text-gray-400"}>
                          {set.confirmed ? "✓" : "○"}
                        </Text>
                      </TouchableOpacity>
                    </View>
                  ))}
                </View>

                <TouchableOpacity 
                  onPress={() => addSet(exerciseIndex)}
                  className="bg-blue-500 p-2 rounded-md"
                >
                  <Text className="text-white text-center">Add Set</Text>
                </TouchableOpacity>
              </View>
            ))}

            <TouchableOpacity 
              onPress={resetWorkout}
              className="bg-red-500 p-3 rounded-md mt-4"
            >
              <Text className="text-white text-center">Cancel Workout</Text>
            </TouchableOpacity>
          </View>
        )}
      </View>
    </ScrollView>
  );
};

export default WorkoutScreen;