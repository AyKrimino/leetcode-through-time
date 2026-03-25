// import "slices"
func twoSum(nums []int, target int) []int {
    mapping := make(map[int]int, len(nums))

    for i, v := range nums {
        mapping[v] = i
    }

    for x, v := range nums {
        if y, ok := mapping[target - v]; ok && y != x {
            return []int{x, y}
        }
    }
    return []int{}
}
    //ret := make(map[int]int, len(nums))
//
    //for i, v := range nums {
    //    ret[v] = i
    //}
//
    //slices.Sort(nums)
    //
    //lPtr := 0
    //rPtr := len(nums)-1
//
    //for {
    //    if nums[lPtr] + nums[rPtr] == target {
    //        return []int{ret[lPtr], ret[rPtr]}
    //    } else if nums[lPtr] + nums[rPtr] > target {
    //        rPtr--
    //    } else if nums[lPtr] + nums[rPtr] < target {
    //        lPtr++
    //    }
    //}
