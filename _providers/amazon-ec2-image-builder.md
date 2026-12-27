---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 44.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 38
  human_in_the_loop: 0
  name: Amazon EC2 Image Builder Agentic Access
  operation_count: 77
  slug: amazon-ec2-image-builder-agentic-access
  summary_line: 77 operations · 38 acting
api_count: 55
apis:
- baseURL: https://imagebuilder.amazonaws.com
  baseurl_source: declared
  description: The CancelImageCreation API from Amazon EC2 Image Builder — 1 operation(s) for cancelimagecreation.
  name: Amazon EC2 Image Builder CancelImageCreation API
  phrasing_intents:
  - id: CancelImageCreation
    intent: Cancel an image build in progress
    question: How do I stop an AMI build that is still running?
  phrasing_ops: 1
  slug: amazon-ec2-image-builder-cancelimagecreation-api
- baseURL: https://imagebuilder.amazonaws.com
  baseurl_source: declared
  description: The CreateComponent API from Amazon EC2 Image Builder — 1 operation(s) for createcomponent.
  name: Amazon EC2 Image Builder CreateComponent API
  phrasing_intents:
  - id: CreateComponent
    intent: Create a build or test component
    question: How do I create a reusable component for my AMI builds?
  phrasing_ops: 1
  slug: amazon-ec2-image-builder-createcomponent-api
- baseURL: https://imagebuilder.amazonaws.com
  baseurl_source: declared
  description: The CreateContainerRecipe API from Amazon EC2 Image Builder — 1 operation(s) for createcontainerrecipe.
  name: Amazon EC2 Image Builder CreateContainerRecipe API
  phrasing_intents:
  - id: CreateContainerRecipe
    intent: Create a container image recipe
    question: How do I define how a container image is built, tested and assessed?
  phrasing_ops: 1
  slug: amazon-ec2-image-builder-createcontainerrecipe-api
- baseURL: https://imagebuilder.amazonaws.com
  baseurl_source: declared
  description: The CreateDistributionConfiguration API from Amazon EC2 Image Builder — 1 operation(s) for createdistributionconfiguration.
  name: Amazon EC2 Image Builder CreateDistributionConfiguration API
  phrasing_intents:
  - id: CreateDistributionConfiguration
    intent: Create a distribution configuration
    question: How do I define where my AMIs are distributed to?
  phrasing_ops: 1
  slug: amazon-ec2-image-builder-createdistributionconfiguration-api
- baseURL: https://imagebuilder.amazonaws.com
  baseurl_source: declared
  description: The CreateImagePipeline API from Amazon EC2 Image Builder — 1 operation(s) for createimagepipeline.
  name: Amazon EC2 Image Builder CreateImagePipeline API
  phrasing_intents:
  - id: CreateImagePipeline
    intent: Create an image pipeline
    question: How do I create a pipeline that builds and distributes images automatically?
  phrasing_ops: 1
  slug: amazon-ec2-image-builder-createimagepipeline-api
- baseURL: https://imagebuilder.amazonaws.com
  baseurl_source: declared
  description: The CreateImageRecipe API from Amazon EC2 Image Builder — 1 operation(s) for createimagerecipe.
  name: Amazon EC2 Image Builder CreateImageRecipe API
  phrasing_intents:
  - id: CreateImageRecipe
    intent: Create an image recipe
    question: How do I define how an AMI is built, tested and assessed?
  phrasing_ops: 1
  slug: amazon-ec2-image-builder-createimagerecipe-api
- baseURL: https://imagebuilder.amazonaws.com
  baseurl_source: declared
  description: The CreateInfrastructureConfiguration API from Amazon EC2 Image Builder — 1 operation(s) for createinfrastructureconfiguration.
  name: Amazon EC2 Image Builder CreateInfrastructureConfiguration API
  phrasing_intents:
  - id: CreateInfrastructureConfiguration
    intent: Create an infrastructure configuration for AMI builds
    question: How do I define the instance type and networking for an AMI build?
  phrasing_ops: 1
  slug: amazon-ec2-image-builder-createinfrastructureconfiguration-api
- baseURL: https://imagebuilder.amazonaws.com
  baseurl_source: declared
  description: The ImportComponent API from Amazon EC2 Image Builder — 1 operation(s) for importcomponent.
  name: Amazon EC2 Image Builder ImportComponent API
  phrasing_intents:
  - id: ImportComponent
    intent: Import a script as an Image Builder component
    question: How do I import a shell script into Image Builder as a component?
  phrasing_ops: 1
  slug: amazon-ec2-image-builder-importcomponent-api
- baseURL: https://imagebuilder.amazonaws.com
  baseurl_source: declared
  description: The ImportVmImage API from Amazon EC2 Image Builder — 1 operation(s) for importvmimage.
  name: Amazon EC2 Image Builder ImportVmImage API
  phrasing_intents:
  - id: ImportVmImage
    intent: Import a VM import task as an image
    question: How do I import an EC2 VM import task into Image Builder as a base image?
  phrasing_ops: 1
  slug: amazon-ec2-image-builder-importvmimage-api
- baseURL: https://imagebuilder.amazonaws.com
  baseurl_source: declared
  description: The ListComponentBuildVersions API from Amazon EC2 Image Builder — 1 operation(s) for listcomponentbuildversions.
  name: Amazon EC2 Image Builder ListComponentBuildVersions API
  phrasing_intents:
  - id: ListComponentBuildVersions
    intent: List build versions of a component
    question: Which build versions exist for a component version ARN?
  phrasing_ops: 1
  slug: amazon-ec2-image-builder-listcomponentbuildversions-api
- baseURL: https://imagebuilder.amazonaws.com
  baseurl_source: declared
  description: The ListContainerRecipes API from Amazon EC2 Image Builder — 1 operation(s) for listcontainerrecipes.
  name: Amazon EC2 Image Builder ListContainerRecipes API
  phrasing_intents:
  - id: ListContainerRecipes
    intent: List container recipes
    question: Which container recipes have I built or been shared with?
  phrasing_ops: 1
  slug: amazon-ec2-image-builder-listcontainerrecipes-api
- baseURL: https://imagebuilder.amazonaws.com
  baseurl_source: declared
  description: The ListDistributionConfigurations API from Amazon EC2 Image Builder — 1 operation(s) for listdistributionconfigurations.
  name: Amazon EC2 Image Builder ListDistributionConfigurations API
  phrasing_intents:
  - id: ListDistributionConfigurations
    intent: List image distribution configurations
    question: Which image distribution configurations are set up for my AMI builds?
  phrasing_ops: 1
  slug: amazon-ec2-image-builder-listdistributionconfigurations-api
- baseURL: https://imagebuilder.amazonaws.com
  baseurl_source: declared
  description: The ListImageBuildVersions API from Amazon EC2 Image Builder — 1 operation(s) for listimagebuildversions.
  name: Amazon EC2 Image Builder ListImageBuildVersions API
  phrasing_intents:
  - id: ListImageBuildVersions
    intent: List build versions of an image
    question: What build versions exist for an AMI I built with Image Builder?
  phrasing_ops: 1
  slug: amazon-ec2-image-builder-listimagebuildversions-api
- baseURL: https://imagebuilder.amazonaws.com
  baseurl_source: declared
  description: The ListImagePackages API from Amazon EC2 Image Builder — 1 operation(s) for listimagepackages.
  name: Amazon EC2 Image Builder ListImagePackages API
  phrasing_intents:
  - id: ListImagePackages
    intent: List packages in an image build version
    question: Which software packages were installed in an image build version?
  phrasing_ops: 1
  slug: amazon-ec2-image-builder-listimagepackages-api
- baseURL: https://imagebuilder.amazonaws.com
  baseurl_source: declared
  description: The ListImagePipelineImages API from Amazon EC2 Image Builder — 1 operation(s) for listimagepipelineimages.
  name: Amazon EC2 Image Builder ListImagePipelineImages API
  phrasing_intents:
  - id: ListImagePipelineImages
    intent: List images created by an image pipeline
    question: Which AMIs has my image pipeline built?
  phrasing_ops: 1
  slug: amazon-ec2-image-builder-listimagepipelineimages-api
- baseURL: https://imagebuilder.amazonaws.com
  baseurl_source: declared
  description: The ListImagePipelines API from Amazon EC2 Image Builder — 1 operation(s) for listimagepipelines.
  name: Amazon EC2 Image Builder ListImagePipelines API
  phrasing_intents:
  - id: ListImagePipelines
    intent: List image pipelines
    question: Which image pipelines are set up in my account?
  phrasing_ops: 1
  slug: amazon-ec2-image-builder-listimagepipelines-api
- baseURL: https://imagebuilder.amazonaws.com
  baseurl_source: declared
  description: The ListImageRecipes API from Amazon EC2 Image Builder — 1 operation(s) for listimagerecipes.
  name: Amazon EC2 Image Builder ListImageRecipes API
  phrasing_intents:
  - id: ListImageRecipes
    intent: List image recipes
    question: Which AMI image recipes are available to me?
  phrasing_ops: 1
  slug: amazon-ec2-image-builder-listimagerecipes-api
- baseURL: https://imagebuilder.amazonaws.com
  baseurl_source: declared
  description: The ListImageScanFindingAggregations API from Amazon EC2 Image Builder — 1 operation(s) for listimagescanfindingaggregations.
  name: Amazon EC2 Image Builder ListImageScanFindingAggregations API
  phrasing_intents:
  - id: ListImageScanFindingAggregations
    intent: Aggregate image scan findings
    question: How do I get a severity breakdown of vulnerabilities found in my AMI builds?
  phrasing_ops: 1
  slug: amazon-ec2-image-builder-listimagescanfindingaggregations-api
- baseURL: https://imagebuilder.amazonaws.com
  baseurl_source: declared
  description: The ListImageScanFindings API from Amazon EC2 Image Builder — 1 operation(s) for listimagescanfindings.
  name: Amazon EC2 Image Builder ListImageScanFindings API
  phrasing_intents:
  - id: ListImageScanFindings
    intent: List scan findings for an image
    question: What vulnerabilities did Amazon Inspector find in my custom AMI?
  phrasing_ops: 1
  slug: amazon-ec2-image-builder-listimagescanfindings-api
- baseURL: https://imagebuilder.amazonaws.com
  baseurl_source: declared
  description: The ListInfrastructureConfigurations API from Amazon EC2 Image Builder — 1 operation(s) for listinfrastructureconfigurations.
  name: Amazon EC2 Image Builder ListInfrastructureConfigurations API
  phrasing_intents:
  - id: ListInfrastructureConfigurations
    intent: List infrastructure configurations
    question: Which infrastructure configurations are available for my image builds?
  phrasing_ops: 1
  slug: amazon-ec2-image-builder-listinfrastructureconfigurations-api
- baseURL: https://imagebuilder.amazonaws.com
  baseurl_source: declared
  description: The ListWorkflowExecutions API from Amazon EC2 Image Builder — 1 operation(s) for listworkflowexecutions.
  name: Amazon EC2 Image Builder ListWorkflowExecutions API
  phrasing_intents:
  - id: ListWorkflowExecutions
    intent: List workflow executions for an image build
    question: What runtime instances ran during an image build version?
  phrasing_ops: 1
  slug: amazon-ec2-image-builder-listworkflowexecutions-api
- baseURL: https://imagebuilder.amazonaws.com
  baseurl_source: declared
  description: The ListWorkflowStepExecutions API from Amazon EC2 Image Builder — 1 operation(s) for listworkflowstepexecutions.
  name: Amazon EC2 Image Builder ListWorkflowStepExecutions API
  phrasing_intents:
  - id: ListWorkflowStepExecutions
    intent: List steps run in a workflow execution
    question: What did each step of a workflow run do when it executed?
  phrasing_ops: 1
  slug: amazon-ec2-image-builder-listworkflowstepexecutions-api
- baseURL: https://imagebuilder.amazonaws.com
  baseurl_source: declared
  description: The PutComponentPolicy API from Amazon EC2 Image Builder — 1 operation(s) for putcomponentpolicy.
  name: Amazon EC2 Image Builder PutComponentPolicy API
  phrasing_intents:
  - id: PutComponentPolicy
    intent: Apply a resource policy to a component
    question: How do I share an AMI component with another account using a resource policy?
  phrasing_ops: 1
  slug: amazon-ec2-image-builder-putcomponentpolicy-api
- baseURL: https://imagebuilder.amazonaws.com
  baseurl_source: declared
  description: The PutContainerRecipePolicy API from Amazon EC2 Image Builder — 1 operation(s) for putcontainerrecipepolicy.
  name: Amazon EC2 Image Builder PutContainerRecipePolicy API
  phrasing_intents:
  - id: PutContainerRecipePolicy
    intent: Apply a policy to a container recipe
    question: How do I share a container recipe with another account?
  phrasing_ops: 1
  slug: amazon-ec2-image-builder-putcontainerrecipepolicy-api
- baseURL: https://imagebuilder.amazonaws.com
  baseurl_source: declared
  description: The PutImagePolicy API from Amazon EC2 Image Builder — 1 operation(s) for putimagepolicy.
  name: Amazon EC2 Image Builder PutImagePolicy API
  phrasing_intents:
  - id: PutImagePolicy
    intent: Apply a resource policy to an image
    question: How do I share an AMI by applying a resource policy to it?
  phrasing_ops: 1
  slug: amazon-ec2-image-builder-putimagepolicy-api
- baseURL: https://imagebuilder.amazonaws.com
  baseurl_source: declared
  description: The PutImageRecipePolicy API from Amazon EC2 Image Builder — 1 operation(s) for putimagerecipepolicy.
  name: Amazon EC2 Image Builder PutImageRecipePolicy API
  phrasing_intents:
  - id: PutImageRecipePolicy
    intent: Apply a policy to an image recipe
    question: How do I share an image recipe with another account?
  phrasing_ops: 1
  slug: amazon-ec2-image-builder-putimagerecipepolicy-api
- baseURL: https://imagebuilder.amazonaws.com
  baseurl_source: declared
  description: The StartImagePipelineExecution API from Amazon EC2 Image Builder — 1 operation(s) for startimagepipelineexecution.
  name: Amazon EC2 Image Builder StartImagePipelineExecution API
  phrasing_intents:
  - id: StartImagePipelineExecution
    intent: Manually trigger an image pipeline
    question: How do I kick off an image build manually instead of waiting for the schedule?
  phrasing_ops: 1
  slug: amazon-ec2-image-builder-startimagepipelineexecution-api
- baseURL: https://imagebuilder.amazonaws.com
  baseurl_source: declared
  description: The Tags API from Amazon EC2 Image Builder — 2 operation(s) for tags.
  name: Amazon EC2 Image Builder Tags API
  phrasing_intents:
  - id: ListTagsForResource
    intent: List tags on an Image Builder resource
    question: What tags are applied to my Image Builder resource?
  - id: TagResource
    intent: Add tags to an Image Builder resource
    question: How do I tag an Image Builder resource with a key and value?
  - id: UntagResource
    intent: Remove tags from an Image Builder resource
    question: How do I remove a tag from an Image Builder resource?
  phrasing_ops: 3
  slug: amazon-ec2-image-builder-tags-api
- baseURL: https://imagebuilder.amazonaws.com
  baseurl_source: declared
  description: The UpdateDistributionConfiguration API from Amazon EC2 Image Builder — 1 operation(s) for updatedistributionconfiguration.
  name: Amazon EC2 Image Builder UpdateDistributionConfiguration API
  phrasing_intents:
  - id: UpdateDistributionConfiguration
    intent: Update a distribution configuration
    question: How do I change the target regions and accounts an image is distributed to?
  phrasing_ops: 1
  slug: amazon-ec2-image-builder-updatedistributionconfiguration-api
- baseURL: https://imagebuilder.amazonaws.com
  baseurl_source: declared
  description: The UpdateImagePipeline API from Amazon EC2 Image Builder — 1 operation(s) for updateimagepipeline.
  name: Amazon EC2 Image Builder UpdateImagePipeline API
  phrasing_intents:
  - id: UpdateImagePipeline
    intent: Update an image pipeline
    question: How do I change the schedule of an image pipeline?
  phrasing_ops: 1
  slug: amazon-ec2-image-builder-updateimagepipeline-api
- baseURL: https://imagebuilder.amazonaws.com
  baseurl_source: declared
  description: The UpdateInfrastructureConfiguration API from Amazon EC2 Image Builder — 1 operation(s) for updateinfrastructureconfiguration.
  name: Amazon EC2 Image Builder UpdateInfrastructureConfiguration API
  phrasing_intents:
  - id: UpdateInfrastructureConfiguration
    intent: Update an AMI build infrastructure configuration
    question: How do I change the instance type or subnet used to build an AMI?
  phrasing_ops: 1
  slug: amazon-ec2-image-builder-updateinfrastructureconfiguration-api
- baseURL: https://imagebuilder.amazonaws.com
  baseurl_source: declared
  description: The DeleteComponent API from Amazon EC2 Image Builder — 1 operation(s) for deletecomponent.
  name: Amazon EC2 Image Builder Delete Component API
  phrasing_intents:
  - id: DeleteComponent
    intent: Delete a component build version
    question: How do I delete a component version I no longer need?
  phrasing_ops: 1
  slug: amazon-ec2-image-builder-deletecomponent-api
- baseURL: https://imagebuilder.amazonaws.com
  baseurl_source: declared
  description: The DeleteContainerRecipe API from Amazon EC2 Image Builder — 1 operation(s) for deletecontainerrecipe.
  name: Amazon EC2 Image Builder Delete Container Recipe API
  phrasing_intents:
  - id: DeleteContainerRecipe
    intent: Delete a container recipe
    question: How do I delete a container recipe I no longer use?
  phrasing_ops: 1
  slug: amazon-ec2-image-builder-deletecontainerrecipe-api
- baseURL: https://imagebuilder.amazonaws.com
  baseurl_source: declared
  description: The DeleteDistributionConfiguration API from Amazon EC2 Image Builder — 1 operation(s) for deletedistributionconfiguration.
  name: Amazon EC2 Image Builder Delete Distribution Configuration API
  phrasing_intents:
  - id: DeleteDistributionConfiguration
    intent: Delete a distribution configuration
    question: How do I delete a distribution configuration I no longer use?
  phrasing_ops: 1
  slug: amazon-ec2-image-builder-deletedistributionconfiguration-api
- baseURL: https://imagebuilder.amazonaws.com
  baseurl_source: declared
  description: The DeleteImage API from Amazon EC2 Image Builder — 1 operation(s) for deleteimage.
  name: Amazon EC2 Image Builder Delete Image API
  phrasing_intents:
  - id: DeleteImage
    intent: Delete an Image Builder image
    question: How do I delete an Image Builder image?
  phrasing_ops: 1
  slug: amazon-ec2-image-builder-deleteimage-api
- baseURL: https://imagebuilder.amazonaws.com
  baseurl_source: declared
  description: The DeleteImagePipeline API from Amazon EC2 Image Builder — 1 operation(s) for deleteimagepipeline.
  name: Amazon EC2 Image Builder Delete Image Pipeline API
  phrasing_intents:
  - id: DeleteImagePipeline
    intent: Delete an image pipeline
    question: How do I delete an image pipeline I no longer use?
  phrasing_ops: 1
  slug: amazon-ec2-image-builder-deleteimagepipeline-api
- baseURL: https://imagebuilder.amazonaws.com
  baseurl_source: declared
  description: The DeleteImageRecipe API from Amazon EC2 Image Builder — 1 operation(s) for deleteimagerecipe.
  name: Amazon EC2 Image Builder Delete Image Recipe API
  phrasing_intents:
  - id: DeleteImageRecipe
    intent: Delete an image recipe
    question: How do I delete an image recipe I no longer need?
  phrasing_ops: 1
  slug: amazon-ec2-image-builder-deleteimagerecipe-api
- baseURL: https://imagebuilder.amazonaws.com
  baseurl_source: declared
  description: The DeleteInfrastructureConfiguration API from Amazon EC2 Image Builder — 1 operation(s) for deleteinfrastructureconfiguration.
  name: Amazon EC2 Image Builder Delete Infrastructure Configuration API
  phrasing_intents:
  - id: DeleteInfrastructureConfiguration
    intent: Delete an infrastructure configuration
    question: Can I delete an infrastructure configuration that an image pipeline still references?
  phrasing_ops: 1
  slug: amazon-ec2-image-builder-deleteinfrastructureconfiguration-api
- baseURL: https://imagebuilder.amazonaws.com
  baseurl_source: declared
  description: The GetComponentPolicy API from Amazon EC2 Image Builder — 1 operation(s) for getcomponentpolicy.
  name: Amazon EC2 Image Builder Get Component Policy API
  phrasing_intents:
  - id: GetComponentPolicy
    intent: Get a component's policy
    question: How do I read the resource policy attached to an Image Builder component?
  phrasing_ops: 1
  slug: amazon-ec2-image-builder-getcomponentpolicy-api
- baseURL: https://imagebuilder.amazonaws.com
  baseurl_source: declared
  description: The GetContainerRecipe API from Amazon EC2 Image Builder — 1 operation(s) for getcontainerrecipe.
  name: Amazon EC2 Image Builder Get Container Recipe API
  phrasing_intents:
  - id: GetContainerRecipe
    intent: Get a container recipe
    question: How do I fetch the details of a container recipe?
  phrasing_ops: 1
  slug: amazon-ec2-image-builder-getcontainerrecipe-api
- baseURL: https://imagebuilder.amazonaws.com
  baseurl_source: declared
  description: The GetContainerRecipePolicy API from Amazon EC2 Image Builder — 1 operation(s) for getcontainerrecipepolicy.
  name: Amazon EC2 Image Builder Get Container Recipe Policy API
  phrasing_intents:
  - id: GetContainerRecipePolicy
    intent: Get a container recipe's resource policy
    question: What permissions are attached to a container recipe?
  phrasing_ops: 1
  slug: amazon-ec2-image-builder-getcontainerrecipepolicy-api
- baseURL: https://imagebuilder.amazonaws.com
  baseurl_source: declared
  description: The GetDistributionConfiguration API from Amazon EC2 Image Builder — 1 operation(s) for getdistributionconfiguration.
  name: Amazon EC2 Image Builder Get Distribution Configuration API
  phrasing_intents:
  - id: GetDistributionConfiguration
    intent: Get an image distribution configuration
    question: How do I view the settings of an AMI distribution configuration?
  phrasing_ops: 1
  slug: amazon-ec2-image-builder-getdistributionconfiguration-api
- baseURL: https://imagebuilder.amazonaws.com
  baseurl_source: declared
  description: The GetImage API from Amazon EC2 Image Builder — 1 operation(s) for getimage.
  name: Amazon EC2 Image Builder Get Image API
  phrasing_intents:
  - id: GetImage
    intent: Get an image build version
    question: How do I retrieve a specific image build version by its ARN?
  phrasing_ops: 1
  slug: amazon-ec2-image-builder-getimage-api
- baseURL: https://imagebuilder.amazonaws.com
  baseurl_source: declared
  description: The GetImagePipeline API from Amazon EC2 Image Builder — 1 operation(s) for getimagepipeline.
  name: Amazon EC2 Image Builder Get Image Pipeline API
  phrasing_intents:
  - id: GetImagePipeline
    intent: Get an image pipeline
    question: How do I look up an image pipeline by its ARN?
  phrasing_ops: 1
  slug: amazon-ec2-image-builder-getimagepipeline-api
- baseURL: https://imagebuilder.amazonaws.com
  baseurl_source: declared
  description: The GetImagePolicy API from Amazon EC2 Image Builder — 1 operation(s) for getimagepolicy.
  name: Amazon EC2 Image Builder Get Image Policy API
  phrasing_intents:
  - id: GetImagePolicy
    intent: Get an image's policy
    question: How do I read the policy attached to an AMI I built?
  phrasing_ops: 1
  slug: amazon-ec2-image-builder-getimagepolicy-api
- baseURL: https://imagebuilder.amazonaws.com
  baseurl_source: declared
  description: The GetImageRecipe API from Amazon EC2 Image Builder — 1 operation(s) for getimagerecipe.
  name: Amazon EC2 Image Builder Get Image Recipe API
  phrasing_intents:
  - id: GetImageRecipe
    intent: Get an image recipe
    question: How do I view the steps and components of an AMI image recipe?
  phrasing_ops: 1
  slug: amazon-ec2-image-builder-getimagerecipe-api
- baseURL: https://imagebuilder.amazonaws.com
  baseurl_source: declared
  description: The GetImageRecipePolicy API from Amazon EC2 Image Builder — 1 operation(s) for getimagerecipepolicy.
  name: Amazon EC2 Image Builder Get Image Recipe Policy API
  phrasing_intents:
  - id: GetImageRecipePolicy
    intent: Get an image recipe's resource policy
    question: How do I read the resource policy attached to an image recipe?
  phrasing_ops: 1
  slug: amazon-ec2-image-builder-getimagerecipepolicy-api
- baseURL: https://imagebuilder.amazonaws.com
  baseurl_source: declared
  description: The GetInfrastructureConfiguration API from Amazon EC2 Image Builder — 1 operation(s) for getinfrastructureconfiguration.
  name: Amazon EC2 Image Builder Get Infrastructure Configuration API
  phrasing_intents:
  - id: GetInfrastructureConfiguration
    intent: Get an infrastructure configuration
    question: How do I view the settings of an EC2 Image Builder infrastructure configuration?
  phrasing_ops: 1
  slug: amazon-ec2-image-builder-getinfrastructureconfiguration-api
- baseURL: https://imagebuilder.amazonaws.com
  baseurl_source: declared
  description: The GetWorkflowExecution API from Amazon EC2 Image Builder — 1 operation(s) for getworkflowexecution.
  name: Amazon EC2 Image Builder Get Workflow Execution API
  phrasing_intents:
  - id: GetWorkflowExecution
    intent: Get a workflow execution's runtime details
    question: How do I see the runtime status of a specific workflow execution?
  phrasing_ops: 1
  slug: amazon-ec2-image-builder-getworkflowexecution-api
- baseURL: https://imagebuilder.amazonaws.com
  baseurl_source: declared
  description: The GetWorkflowStepExecution API from Amazon EC2 Image Builder — 1 operation(s) for getworkflowstepexecution.
  name: Amazon EC2 Image Builder Get Workflow Step Execution API
  phrasing_intents:
  - id: GetWorkflowStepExecution
    intent: Get a workflow step's runtime execution
    question: How do I see the runtime details of a step execution in an image build?
  phrasing_ops: 1
  slug: amazon-ec2-image-builder-getworkflowstepexecution-api
- baseURL: https://imagebuilder.amazonaws.com
  baseurl_source: declared
  description: The Get Component API from Amazon EC2 Image Builder — 1 operation(s) for get component.
  name: Amazon EC2 Image Builder Get Component API
  phrasing_intents:
  - id: GetComponent
    intent: Get an Image Builder component
    question: How do I retrieve a component's details from Image Builder?
  phrasing_ops: 1
  slug: amazon-ec2-image-builder-get-component-api
- baseURL: https://imagebuilder.amazonaws.com
  baseurl_source: declared
  description: The Ec2 Image Builder Operations API from Amazon EC2 Image Builder — 21 operation(s) for ec2 image builder operations.
  name: Amazon EC2 Image Builder Ec2 Image Builder Operations API
  phrasing_intents:
  - id: CancelLifecycleExecution
    intent: Cancel a running lifecycle execution
    question: How do I stop a lifecycle policy run that's still in progress?
  - id: CreateLifecyclePolicy
    intent: Create a lifecycle policy
    question: How do I create a policy that automatically deletes old AMIs?
  - id: CreateWorkflow
    intent: Create a workflow
    question: How do I create a reusable workflow for image builds?
  - id: DeleteLifecyclePolicy
    intent: Delete a lifecycle policy
    question: How do I remove a lifecycle policy so it stops running?
  - id: DeleteWorkflow
    intent: Delete a workflow build version
    question: How do I delete a workflow version I no longer need?
  - id: DistributeImage
    intent: Distribute an existing AMI to Regions
    question: How do I distribute an AMI I already built to other Regions?
  - id: GetLifecycleExecution
    intent: Get a lifecycle execution's runtime status
    question: What is the current status of a lifecycle execution?
  - id: GetLifecyclePolicy
    intent: Get a lifecycle policy's details
    question: What rules does a lifecycle policy contain?
  phrasing_ops: 21
  slug: amazon-ec2-image-builder-operations-api
- baseURL: https://imagebuilder.amazonaws.com
  baseurl_source: declared
  description: The Create Image API from Amazon EC2 Image Builder — 1 operation(s) for create image.
  name: Amazon EC2 Image Builder Create Image API
  phrasing_intents:
  - id: CreateImage
    intent: Create an AMI from a recipe
    question: How do I build a new AMI from an image recipe?
  phrasing_ops: 1
  slug: amazon-ec2-image-builder-create-image-api
- baseURL: https://imagebuilder.amazonaws.com
  baseurl_source: declared
  description: The List Components API from Amazon EC2 Image Builder — 1 operation(s) for list components.
  name: Amazon EC2 Image Builder List Components API
  phrasing_intents:
  - id: ListComponents
    intent: List Image Builder components
    question: Which custom components have I created in Image Builder?
  phrasing_ops: 1
  slug: amazon-ec2-image-builder-list-components-api
- baseURL: https://imagebuilder.amazonaws.com
  baseurl_source: declared
  description: The List Images API from Amazon EC2 Image Builder — 1 operation(s) for list images.
  name: Amazon EC2 Image Builder List Images API
  phrasing_intents:
  - id: ListImages
    intent: List AMI images I can access
    question: Which AMI images have I built with Image Builder?
  phrasing_ops: 1
  slug: amazon-ec2-image-builder-list-images-api
arazzos:
- description: Build a component and container recipe, create infrastructure, and wire them into a container image pipeline.
  name: Amazon EC2 Image Builder Assemble Container Pipeline
  slug: amazon-ec2-image-builder-assemble-container-pipeline-workflow
- description: Build a component, image recipe, and infrastructure configuration, then wire them into a new image pipeline.
  name: Amazon EC2 Image Builder Assemble Image Pipeline
  slug: amazon-ec2-image-builder-assemble-image-pipeline-workflow
- description: Build an image, poll it to a terminal state, and delete the image resource if the build failed.
  name: Amazon EC2 Image Builder Build Image with Failure Cleanup
  slug: amazon-ec2-image-builder-build-image-with-failure-cleanup-workflow
- description: Start an image build, inspect its state, and cancel it while it is still in a non-terminal state.
  name: Amazon EC2 Image Builder Cancel Running Image Build
  slug: amazon-ec2-image-builder-cancel-running-image-build-workflow
- description: Create a component, list its build versions, and read the full detail of the created component.
  name: Amazon EC2 Image Builder Component Version Audit
  slug: amazon-ec2-image-builder-component-version-audit-workflow
- description: Create an image from a recipe and poll its build state until it reaches a terminal status.
  name: Amazon EC2 Image Builder Create Image and Poll
  slug: amazon-ec2-image-builder-create-image-and-poll-workflow
- description: Read an image pipeline, delete it, then delete the image recipe and infrastructure configuration it used.
  name: Amazon EC2 Image Builder Decommission Pipeline Stack
  slug: amazon-ec2-image-builder-decommission-pipeline-stack-workflow
- description: Create a distribution configuration, build an image that uses it, and poll until distribution completes.
  name: Amazon EC2 Image Builder Distribute Image
  slug: amazon-ec2-image-builder-distribute-image-workflow
- description: List the images a pipeline has produced and read the full detail of the most recent one.
  name: Amazon EC2 Image Builder Inspect Latest Pipeline Image
  slug: amazon-ec2-image-builder-inspect-latest-pipeline-image-workflow
- description: Manually trigger an image pipeline execution and poll the produced image until it finishes.
  name: Amazon EC2 Image Builder Run Pipeline and Poll
  slug: amazon-ec2-image-builder-run-pipeline-and-poll-workflow
- description: Build an image with vulnerability scanning enabled, poll it to completion, and list the scan findings.
  name: Amazon EC2 Image Builder Scan Image and Review Findings
  slug: amazon-ec2-image-builder-scan-image-and-review-findings-workflow
- description: Read an existing image pipeline, point it at a new distribution configuration, enable it, and trigger a build.
  name: Amazon EC2 Image Builder Update Pipeline and Run
  slug: amazon-ec2-image-builder-update-pipeline-and-run-workflow
artifact_total: 1333
collections:
- collection_type: postman
  name: EC2 Image Builder CancelImageCreation API
  slug: postman-amazon-ec2-image-builder-cancelimagecreation-api
- collection_type: postman
  name: EC2 Image Builder CancelImageCreation CreateComponent API
  slug: postman-amazon-ec2-image-builder-createcomponent-api
- collection_type: postman
  name: EC2 Image Builder CancelImageCreation CreateContainerRecipe API
  slug: postman-amazon-ec2-image-builder-createcontainerrecipe-api
- collection_type: postman
  name: EC2 Image Builder CancelImageCreation CreateDistributionConfiguration API
  slug: postman-amazon-ec2-image-builder-createdistributionconfiguration-api
- collection_type: postman
  name: EC2 Image Builder CancelImageCreation CreateImage API
  slug: postman-amazon-ec2-image-builder-createimage-api
- collection_type: postman
  name: EC2 Image Builder CancelImageCreation CreateImagePipeline API
  slug: postman-amazon-ec2-image-builder-createimagepipeline-api
- collection_type: postman
  name: EC2 Image Builder CancelImageCreation CreateImageRecipe API
  slug: postman-amazon-ec2-image-builder-createimagerecipe-api
- collection_type: postman
  name: EC2 Image Builder CancelImageCreation CreateInfrastructureConfiguration API
  slug: postman-amazon-ec2-image-builder-createinfrastructureconfiguration-api
- collection_type: postman
  name: EC2 Image Builder CancelImageCreation DeleteComponent#componentBuildVersionArn API
  slug: postman-amazon-ec2-image-builder-deletecomponent-componentbuildversionarn-api
- collection_type: postman
  name: EC2 Image Builder CancelImageCreation DeleteContainerRecipe#containerRecipeArn API
  slug: postman-amazon-ec2-image-builder-deletecontainerrecipe-containerrecipearn-api
- collection_type: postman
  name: EC2 Image Builder CancelImageCreation DeleteDistributionConfiguration#distributionConfigurationArn API
  slug: postman-amazon-ec2-image-builder-deletedistributionconfiguration-distributionconfigurationarn-api
- collection_type: postman
  name: EC2 Image Builder CancelImageCreation DeleteImage#imageBuildVersionArn API
  slug: postman-amazon-ec2-image-builder-deleteimage-imagebuildversionarn-api
- collection_type: postman
  name: EC2 Image Builder CancelImageCreation DeleteImagePipeline#imagePipelineArn API
  slug: postman-amazon-ec2-image-builder-deleteimagepipeline-imagepipelinearn-api
- collection_type: postman
  name: EC2 Image Builder CancelImageCreation DeleteImageRecipe#imageRecipeArn API
  slug: postman-amazon-ec2-image-builder-deleteimagerecipe-imagerecipearn-api
- collection_type: postman
  name: EC2 Image Builder CancelImageCreation DeleteInfrastructureConfiguration#infrastructureConfigurationArn API
  slug: postman-amazon-ec2-image-builder-deleteinfrastructureconfiguration-infrastructureconfigurationarn-api
- collection_type: postman
  name: EC2 Image Builder CancelImageCreation GetComponent#componentBuildVersionArn API
  slug: postman-amazon-ec2-image-builder-getcomponent-componentbuildversionarn-api
- collection_type: postman
  name: EC2 Image Builder CancelImageCreation GetComponentPolicy#componentArn API
  slug: postman-amazon-ec2-image-builder-getcomponentpolicy-componentarn-api
- collection_type: postman
  name: EC2 Image Builder CancelImageCreation GetContainerRecipe#containerRecipeArn API
  slug: postman-amazon-ec2-image-builder-getcontainerrecipe-containerrecipearn-api
- collection_type: postman
  name: EC2 Image Builder CancelImageCreation GetContainerRecipePolicy#containerRecipeArn API
  slug: postman-amazon-ec2-image-builder-getcontainerrecipepolicy-containerrecipearn-api
- collection_type: postman
  name: EC2 Image Builder CancelImageCreation GetDistributionConfiguration#distributionConfigurationArn API
  slug: postman-amazon-ec2-image-builder-getdistributionconfiguration-distributionconfigurationarn-api
- collection_type: postman
  name: EC2 Image Builder CancelImageCreation GetImage#imageBuildVersionArn API
  slug: postman-amazon-ec2-image-builder-getimage-imagebuildversionarn-api
- collection_type: postman
  name: EC2 Image Builder CancelImageCreation GetImagePipeline#imagePipelineArn API
  slug: postman-amazon-ec2-image-builder-getimagepipeline-imagepipelinearn-api
- collection_type: postman
  name: EC2 Image Builder CancelImageCreation GetImagePolicy#imageArn API
  slug: postman-amazon-ec2-image-builder-getimagepolicy-imagearn-api
- collection_type: postman
  name: EC2 Image Builder CancelImageCreation GetImageRecipe#imageRecipeArn API
  slug: postman-amazon-ec2-image-builder-getimagerecipe-imagerecipearn-api
- collection_type: postman
  name: EC2 Image Builder CancelImageCreation GetImageRecipePolicy#imageRecipeArn API
  slug: postman-amazon-ec2-image-builder-getimagerecipepolicy-imagerecipearn-api
- collection_type: postman
  name: EC2 Image Builder CancelImageCreation GetInfrastructureConfiguration#infrastructureConfigurationArn API
  slug: postman-amazon-ec2-image-builder-getinfrastructureconfiguration-infrastructureconfigurationarn-api
- collection_type: postman
  name: EC2 Image Builder CancelImageCreation GetWorkflowExecution#workflowExecutionId API
  slug: postman-amazon-ec2-image-builder-getworkflowexecution-workflowexecutionid-api
- collection_type: postman
  name: EC2 Image Builder CancelImageCreation GetWorkflowStepExecution#stepExecutionId API
  slug: postman-amazon-ec2-image-builder-getworkflowstepexecution-stepexecutionid-api
- collection_type: postman
  name: EC2 Image Builder CancelImageCreation ImportComponent API
  slug: postman-amazon-ec2-image-builder-importcomponent-api
- collection_type: postman
  name: EC2 Image Builder CancelImageCreation ImportVmImage API
  slug: postman-amazon-ec2-image-builder-importvmimage-api
- collection_type: postman
  name: EC2 Image Builder CancelImageCreation ListComponentBuildVersions API
  slug: postman-amazon-ec2-image-builder-listcomponentbuildversions-api
- collection_type: postman
  name: EC2 Image Builder CancelImageCreation ListComponents API
  slug: postman-amazon-ec2-image-builder-listcomponents-api
- collection_type: postman
  name: EC2 Image Builder CancelImageCreation ListContainerRecipes API
  slug: postman-amazon-ec2-image-builder-listcontainerrecipes-api
- collection_type: postman
  name: EC2 Image Builder CancelImageCreation ListDistributionConfigurations API
  slug: postman-amazon-ec2-image-builder-listdistributionconfigurations-api
- collection_type: postman
  name: EC2 Image Builder CancelImageCreation ListImageBuildVersions API
  slug: postman-amazon-ec2-image-builder-listimagebuildversions-api
- collection_type: postman
  name: EC2 Image Builder CancelImageCreation ListImagePackages API
  slug: postman-amazon-ec2-image-builder-listimagepackages-api
- collection_type: postman
  name: EC2 Image Builder CancelImageCreation ListImagePipelineImages API
  slug: postman-amazon-ec2-image-builder-listimagepipelineimages-api
- collection_type: postman
  name: EC2 Image Builder CancelImageCreation ListImagePipelines API
  slug: postman-amazon-ec2-image-builder-listimagepipelines-api
- collection_type: postman
  name: EC2 Image Builder CancelImageCreation ListImageRecipes API
  slug: postman-amazon-ec2-image-builder-listimagerecipes-api
- collection_type: postman
  name: EC2 Image Builder CancelImageCreation ListImages API
  slug: postman-amazon-ec2-image-builder-listimages-api
- collection_type: postman
  name: EC2 Image Builder CancelImageCreation ListImageScanFindingAggregations API
  slug: postman-amazon-ec2-image-builder-listimagescanfindingaggregations-api
- collection_type: postman
  name: EC2 Image Builder CancelImageCreation ListImageScanFindings API
  slug: postman-amazon-ec2-image-builder-listimagescanfindings-api
- collection_type: postman
  name: EC2 Image Builder CancelImageCreation ListInfrastructureConfigurations API
  slug: postman-amazon-ec2-image-builder-listinfrastructureconfigurations-api
- collection_type: postman
  name: EC2 Image Builder CancelImageCreation ListWorkflowExecutions API
  slug: postman-amazon-ec2-image-builder-listworkflowexecutions-api
- collection_type: postman
  name: EC2 Image Builder CancelImageCreation ListWorkflowStepExecutions API
  slug: postman-amazon-ec2-image-builder-listworkflowstepexecutions-api
- collection_type: postman
  name: EC2 Image Builder CancelImageCreation PutComponentPolicy API
  slug: postman-amazon-ec2-image-builder-putcomponentpolicy-api
- collection_type: postman
  name: EC2 Image Builder CancelImageCreation PutContainerRecipePolicy API
  slug: postman-amazon-ec2-image-builder-putcontainerrecipepolicy-api
- collection_type: postman
  name: EC2 Image Builder CancelImageCreation PutImagePolicy API
  slug: postman-amazon-ec2-image-builder-putimagepolicy-api
- collection_type: postman
  name: EC2 Image Builder CancelImageCreation PutImageRecipePolicy API
  slug: postman-amazon-ec2-image-builder-putimagerecipepolicy-api
- collection_type: postman
  name: EC2 Image Builder CancelImageCreation StartImagePipelineExecution API
  slug: postman-amazon-ec2-image-builder-startimagepipelineexecution-api
- collection_type: postman
  name: EC2 Image Builder CancelImageCreation Tags API
  slug: postman-amazon-ec2-image-builder-tags-api
- collection_type: postman
  name: EC2 Image Builder CancelImageCreation UpdateDistributionConfiguration API
  slug: postman-amazon-ec2-image-builder-updatedistributionconfiguration-api
- collection_type: postman
  name: EC2 Image Builder CancelImageCreation UpdateImagePipeline API
  slug: postman-amazon-ec2-image-builder-updateimagepipeline-api
- collection_type: postman
  name: EC2 Image Builder CancelImageCreation UpdateInfrastructureConfiguration API
  slug: postman-amazon-ec2-image-builder-updateinfrastructureconfiguration-api
- collection_type: open
  name: EC2 Image Builder CancelImageCreation API
  slug: open-amazon-ec2-image-builder-cancelimagecreation-api
- collection_type: open
  name: EC2 Image Builder CancelImageCreation CreateComponent API
  slug: open-amazon-ec2-image-builder-createcomponent-api
- collection_type: open
  name: EC2 Image Builder CancelImageCreation CreateContainerRecipe API
  slug: open-amazon-ec2-image-builder-createcontainerrecipe-api
- collection_type: open
  name: EC2 Image Builder CancelImageCreation CreateDistributionConfiguration API
  slug: open-amazon-ec2-image-builder-createdistributionconfiguration-api
- collection_type: open
  name: EC2 Image Builder CancelImageCreation CreateImage API
  slug: open-amazon-ec2-image-builder-createimage-api
- collection_type: open
  name: EC2 Image Builder CancelImageCreation CreateImagePipeline API
  slug: open-amazon-ec2-image-builder-createimagepipeline-api
- collection_type: open
  name: EC2 Image Builder CancelImageCreation CreateImageRecipe API
  slug: open-amazon-ec2-image-builder-createimagerecipe-api
- collection_type: open
  name: EC2 Image Builder CancelImageCreation CreateInfrastructureConfiguration API
  slug: open-amazon-ec2-image-builder-createinfrastructureconfiguration-api
- collection_type: open
  name: EC2 Image Builder CancelImageCreation DeleteComponent#componentBuildVersionArn API
  slug: open-amazon-ec2-image-builder-deletecomponent-componentbuildversionarn-api
- collection_type: open
  name: EC2 Image Builder CancelImageCreation DeleteContainerRecipe#containerRecipeArn API
  slug: open-amazon-ec2-image-builder-deletecontainerrecipe-containerrecipearn-api
- collection_type: open
  name: EC2 Image Builder CancelImageCreation DeleteDistributionConfiguration#distributionConfigurationArn API
  slug: open-amazon-ec2-image-builder-deletedistributionconfiguration-distributionconfigurationarn-api
- collection_type: open
  name: EC2 Image Builder CancelImageCreation DeleteImage#imageBuildVersionArn API
  slug: open-amazon-ec2-image-builder-deleteimage-imagebuildversionarn-api
- collection_type: open
  name: EC2 Image Builder CancelImageCreation DeleteImagePipeline#imagePipelineArn API
  slug: open-amazon-ec2-image-builder-deleteimagepipeline-imagepipelinearn-api
- collection_type: open
  name: EC2 Image Builder CancelImageCreation DeleteImageRecipe#imageRecipeArn API
  slug: open-amazon-ec2-image-builder-deleteimagerecipe-imagerecipearn-api
- collection_type: open
  name: EC2 Image Builder CancelImageCreation DeleteInfrastructureConfiguration#infrastructureConfigurationArn API
  slug: open-amazon-ec2-image-builder-deleteinfrastructureconfiguration-infrastructureconfigurationarn-api
- collection_type: open
  name: EC2 Image Builder CancelImageCreation GetComponent#componentBuildVersionArn API
  slug: open-amazon-ec2-image-builder-getcomponent-componentbuildversionarn-api
- collection_type: open
  name: EC2 Image Builder CancelImageCreation GetComponentPolicy#componentArn API
  slug: open-amazon-ec2-image-builder-getcomponentpolicy-componentarn-api
- collection_type: open
  name: EC2 Image Builder CancelImageCreation GetContainerRecipe#containerRecipeArn API
  slug: open-amazon-ec2-image-builder-getcontainerrecipe-containerrecipearn-api
- collection_type: open
  name: EC2 Image Builder CancelImageCreation GetContainerRecipePolicy#containerRecipeArn API
  slug: open-amazon-ec2-image-builder-getcontainerrecipepolicy-containerrecipearn-api
- collection_type: open
  name: EC2 Image Builder CancelImageCreation GetDistributionConfiguration#distributionConfigurationArn API
  slug: open-amazon-ec2-image-builder-getdistributionconfiguration-distributionconfigurationarn-api
- collection_type: open
  name: EC2 Image Builder CancelImageCreation GetImage#imageBuildVersionArn API
  slug: open-amazon-ec2-image-builder-getimage-imagebuildversionarn-api
- collection_type: open
  name: EC2 Image Builder CancelImageCreation GetImagePipeline#imagePipelineArn API
  slug: open-amazon-ec2-image-builder-getimagepipeline-imagepipelinearn-api
- collection_type: open
  name: EC2 Image Builder CancelImageCreation GetImagePolicy#imageArn API
  slug: open-amazon-ec2-image-builder-getimagepolicy-imagearn-api
- collection_type: open
  name: EC2 Image Builder CancelImageCreation GetImageRecipe#imageRecipeArn API
  slug: open-amazon-ec2-image-builder-getimagerecipe-imagerecipearn-api
- collection_type: open
  name: EC2 Image Builder CancelImageCreation GetImageRecipePolicy#imageRecipeArn API
  slug: open-amazon-ec2-image-builder-getimagerecipepolicy-imagerecipearn-api
- collection_type: open
  name: EC2 Image Builder CancelImageCreation GetInfrastructureConfiguration#infrastructureConfigurationArn API
  slug: open-amazon-ec2-image-builder-getinfrastructureconfiguration-infrastructureconfigurationarn-api
- collection_type: open
  name: EC2 Image Builder CancelImageCreation GetWorkflowExecution#workflowExecutionId API
  slug: open-amazon-ec2-image-builder-getworkflowexecution-workflowexecutionid-api
- collection_type: open
  name: EC2 Image Builder CancelImageCreation GetWorkflowStepExecution#stepExecutionId API
  slug: open-amazon-ec2-image-builder-getworkflowstepexecution-stepexecutionid-api
- collection_type: open
  name: EC2 Image Builder CancelImageCreation ImportComponent API
  slug: open-amazon-ec2-image-builder-importcomponent-api
- collection_type: open
  name: EC2 Image Builder CancelImageCreation ImportVmImage API
  slug: open-amazon-ec2-image-builder-importvmimage-api
- collection_type: open
  name: EC2 Image Builder CancelImageCreation ListComponentBuildVersions API
  slug: open-amazon-ec2-image-builder-listcomponentbuildversions-api
- collection_type: open
  name: EC2 Image Builder CancelImageCreation ListComponents API
  slug: open-amazon-ec2-image-builder-listcomponents-api
- collection_type: open
  name: EC2 Image Builder CancelImageCreation ListContainerRecipes API
  slug: open-amazon-ec2-image-builder-listcontainerrecipes-api
- collection_type: open
  name: EC2 Image Builder CancelImageCreation ListDistributionConfigurations API
  slug: open-amazon-ec2-image-builder-listdistributionconfigurations-api
- collection_type: open
  name: EC2 Image Builder CancelImageCreation ListImageBuildVersions API
  slug: open-amazon-ec2-image-builder-listimagebuildversions-api
- collection_type: open
  name: EC2 Image Builder CancelImageCreation ListImagePackages API
  slug: open-amazon-ec2-image-builder-listimagepackages-api
- collection_type: open
  name: EC2 Image Builder CancelImageCreation ListImagePipelineImages API
  slug: open-amazon-ec2-image-builder-listimagepipelineimages-api
- collection_type: open
  name: EC2 Image Builder CancelImageCreation ListImagePipelines API
  slug: open-amazon-ec2-image-builder-listimagepipelines-api
- collection_type: open
  name: EC2 Image Builder CancelImageCreation ListImageRecipes API
  slug: open-amazon-ec2-image-builder-listimagerecipes-api
- collection_type: open
  name: EC2 Image Builder CancelImageCreation ListImages API
  slug: open-amazon-ec2-image-builder-listimages-api
- collection_type: open
  name: EC2 Image Builder CancelImageCreation ListImageScanFindingAggregations API
  slug: open-amazon-ec2-image-builder-listimagescanfindingaggregations-api
- collection_type: open
  name: EC2 Image Builder CancelImageCreation ListImageScanFindings API
  slug: open-amazon-ec2-image-builder-listimagescanfindings-api
- collection_type: open
  name: EC2 Image Builder CancelImageCreation ListInfrastructureConfigurations API
  slug: open-amazon-ec2-image-builder-listinfrastructureconfigurations-api
- collection_type: open
  name: EC2 Image Builder CancelImageCreation ListWorkflowExecutions API
  slug: open-amazon-ec2-image-builder-listworkflowexecutions-api
- collection_type: open
  name: EC2 Image Builder CancelImageCreation ListWorkflowStepExecutions API
  slug: open-amazon-ec2-image-builder-listworkflowstepexecutions-api
- collection_type: open
  name: EC2 Image Builder CancelImageCreation PutComponentPolicy API
  slug: open-amazon-ec2-image-builder-putcomponentpolicy-api
- collection_type: open
  name: EC2 Image Builder CancelImageCreation PutContainerRecipePolicy API
  slug: open-amazon-ec2-image-builder-putcontainerrecipepolicy-api
- collection_type: open
  name: EC2 Image Builder CancelImageCreation PutImagePolicy API
  slug: open-amazon-ec2-image-builder-putimagepolicy-api
- collection_type: open
  name: EC2 Image Builder CancelImageCreation PutImageRecipePolicy API
  slug: open-amazon-ec2-image-builder-putimagerecipepolicy-api
- collection_type: open
  name: EC2 Image Builder CancelImageCreation StartImagePipelineExecution API
  slug: open-amazon-ec2-image-builder-startimagepipelineexecution-api
- collection_type: open
  name: EC2 Image Builder CancelImageCreation Tags API
  slug: open-amazon-ec2-image-builder-tags-api
- collection_type: open
  name: EC2 Image Builder CancelImageCreation UpdateDistributionConfiguration API
  slug: open-amazon-ec2-image-builder-updatedistributionconfiguration-api
- collection_type: open
  name: EC2 Image Builder CancelImageCreation UpdateImagePipeline API
  slug: open-amazon-ec2-image-builder-updateimagepipeline-api
- collection_type: open
  name: EC2 Image Builder CancelImageCreation UpdateInfrastructureConfiguration API
  slug: open-amazon-ec2-image-builder-updateinfrastructureconfiguration-api
common:
- group: design
  href: https://artifacts.apis.io/amazon-ec2-image-builder/rules/amazon-ec2-image-builder-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-ec2-image-builder-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-ec2-image-builder/rules/amazon-ec2-image-builder-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-ec2-image-builder-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-ec2-image-builder/rules/amazon-ec2-image-builder-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-ec2-image-builder-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-ec2-image-builder/vocabulary/amazon-ec2-image-builder-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-ec2-image-builder-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/amazon-ec2-image-builder/data-model/amazon-ec2-image-builder-data-model.yml
  title: ''
  type: DataModel
  url: data-model/amazon-ec2-image-builder-data-model.yml
- group: build
  href: https://artifacts.apis.io/amazon-ec2-image-builder/cli/amazon-ec2-image-builder-cli.yml
  title: ''
  type: CLI
  url: cli/amazon-ec2-image-builder-cli.yml
- group: operate
  href: https://artifacts.apis.io/amazon-ec2-image-builder/changelog/amazon-ec2-image-builder-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/amazon-ec2-image-builder-changelog.yml
- group: design
  href: https://artifacts.apis.io/amazon-ec2-image-builder/conventions/amazon-ec2-image-builder-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/amazon-ec2-image-builder-conventions.yml
- group: design
  href: https://artifacts.apis.io/amazon-ec2-image-builder/conventions/amazon-ec2-image-builder-conventions.yml
  title: ''
  type: Conventions
  url: conventions/amazon-ec2-image-builder-conventions.yml
- group: design
  href: https://artifacts.apis.io/amazon-ec2-image-builder/lifecycle/amazon-ec2-image-builder-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/amazon-ec2-image-builder-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/amazon-ec2-image-builder/errors/amazon-ec2-image-builder-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/amazon-ec2-image-builder-error-codes.yml
- group: design
  href: https://artifacts.apis.io/amazon-ec2-image-builder/errors/amazon-ec2-image-builder-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/amazon-ec2-image-builder-problem-types.yml
- group: design
  href: https://artifacts.apis.io/amazon-ec2-image-builder/conformance/amazon-ec2-image-builder-conformance.yml
  title: ''
  type: Conformance
  url: conformance/amazon-ec2-image-builder-conformance.yml
- group: agent
  href: https://artifacts.apis.io/amazon-ec2-image-builder/llms/amazon-ec2-image-builder-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amazon-ec2-image-builder-llms.txt
- group: agent
  href: https://artifacts.apis.io/amazon-ec2-image-builder/mcp/amazon-ec2-image-builder-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/amazon-ec2-image-builder-mcp.yml
- group: auth
  href: https://artifacts.apis.io/amazon-ec2-image-builder/well-known/amazon-ec2-image-builder-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-ec2-image-builder-security.txt
- group: auth
  href: https://artifacts.apis.io/amazon-ec2-image-builder/well-known/amazon-ec2-image-builder-repost-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-ec2-image-builder-repost-security.txt
- group: auth
  href: https://artifacts.apis.io/amazon-ec2-image-builder/well-known/amazon-ec2-image-builder-builder-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-ec2-image-builder-builder-security.txt
- group: agent
  href: https://artifacts.apis.io/amazon-ec2-image-builder/well-known/amazon-ec2-image-builder-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amazon-ec2-image-builder-well-known.yml
- group: other
  href: https://artifacts.apis.io/amazon-ec2-image-builder/hosts/amazon-ec2-image-builder-hosts.yml
  title: ''
  type: Hosts
  url: hosts/amazon-ec2-image-builder-hosts.yml
- group: other
  href: https://artifacts.apis.io/amazon-ec2-image-builder/vendors/amazon-ec2-image-builder-vendors.yml
  title: ''
  type: Vendors
  url: vendors/amazon-ec2-image-builder-vendors.yml
- group: build
  href: https://artifacts.apis.io/amazon-ec2-image-builder/packages/amazon-ec2-image-builder-packages.yml
  title: ''
  type: SDKs
  url: packages/amazon-ec2-image-builder-packages.yml
- group: build
  href: https://artifacts.apis.io/amazon-ec2-image-builder/packages/amazon-ec2-image-builder-packages.yml
  title: ''
  type: Packages
  url: packages/amazon-ec2-image-builder-packages.yml
- group: company
  title: ''
  type: Newsroom
  url: https://aws.amazon.com/media/?nc2=h_sol_ind_med
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.amazon.com/frustration-free-setup
- group: commercial
  href: https://artifacts.apis.io/amazon-ec2-image-builder/plans/amazon-ec2-image-builder-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/amazon-ec2-image-builder-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/amazon-ec2-image-builder/rate-limits/amazon-ec2-image-builder-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/amazon-ec2-image-builder-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-ec2-image-builder/finops/amazon-ec2-image-builder-finops.yml
  title: ''
  type: FinOps
  url: finops/amazon-ec2-image-builder-finops.yml
- group: company
  title: ''
  type: Website
  url: https://aws.amazon.com/image-builder/
- group: other
  href: https://artifacts.apis.io/amazon-ec2-image-builder/capabilities/amazon-ec2-image-builder-capability-edges.yml
  title: Amazon EC2 Image Builder Business Capability Map
  type: CapabilityMap
  url: capabilities/amazon-ec2-image-builder-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/amazon-ec2-image-builder/agentic-access/amazon-ec2-image-builder-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/amazon-ec2-image-builder-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/amazon-ec2-image-builder/security/amazon-ec2-image-builder-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/amazon-ec2-image-builder-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/amazon-ec2-image-builder/security/amazon-ec2-image-builder-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/amazon-ec2-image-builder-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/amazon-ec2-image-builder/security/amazon-ec2-image-builder-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amazon-ec2-image-builder-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/amazon-ec2-image-builder/authentication/amazon-ec2-image-builder-authentication.yml
  title: ''
  type: Authentication
  url: authentication/amazon-ec2-image-builder-authentication.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/amazon-ec2-image-builder/overview
- group: design
  href: https://artifacts.apis.io/amazon-ec2-image-builder/arazzo/amazon-ec2-image-builder-assemble-container-pipeline-workflow.yml
  title: Amazon EC2 Image Builder Assemble Container Pipeline
  type: Arazzo
  url: arazzo/amazon-ec2-image-builder-assemble-container-pipeline-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-ec2-image-builder/arazzo/amazon-ec2-image-builder-assemble-image-pipeline-workflow.yml
  title: Amazon EC2 Image Builder Assemble Image Pipeline
  type: Arazzo
  url: arazzo/amazon-ec2-image-builder-assemble-image-pipeline-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-ec2-image-builder/arazzo/amazon-ec2-image-builder-build-image-with-failure-cleanup-workflow.yml
  title: Amazon EC2 Image Builder Build Image with Failure Cleanup
  type: Arazzo
  url: arazzo/amazon-ec2-image-builder-build-image-with-failure-cleanup-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-ec2-image-builder/arazzo/amazon-ec2-image-builder-cancel-running-image-build-workflow.yml
  title: Amazon EC2 Image Builder Cancel Running Image Build
  type: Arazzo
  url: arazzo/amazon-ec2-image-builder-cancel-running-image-build-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-ec2-image-builder/arazzo/amazon-ec2-image-builder-component-version-audit-workflow.yml
  title: Amazon EC2 Image Builder Component Version Audit
  type: Arazzo
  url: arazzo/amazon-ec2-image-builder-component-version-audit-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-ec2-image-builder/arazzo/amazon-ec2-image-builder-create-image-and-poll-workflow.yml
  title: Amazon EC2 Image Builder Create Image and Poll
  type: Arazzo
  url: arazzo/amazon-ec2-image-builder-create-image-and-poll-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-ec2-image-builder/arazzo/amazon-ec2-image-builder-decommission-pipeline-stack-workflow.yml
  title: Amazon EC2 Image Builder Decommission Pipeline Stack
  type: Arazzo
  url: arazzo/amazon-ec2-image-builder-decommission-pipeline-stack-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-ec2-image-builder/arazzo/amazon-ec2-image-builder-distribute-image-workflow.yml
  title: Amazon EC2 Image Builder Distribute Image
  type: Arazzo
  url: arazzo/amazon-ec2-image-builder-distribute-image-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-ec2-image-builder/arazzo/amazon-ec2-image-builder-inspect-latest-pipeline-image-workflow.yml
  title: Amazon EC2 Image Builder Inspect Latest Pipeline Image
  type: Arazzo
  url: arazzo/amazon-ec2-image-builder-inspect-latest-pipeline-image-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-ec2-image-builder/arazzo/amazon-ec2-image-builder-run-pipeline-and-poll-workflow.yml
  title: Amazon EC2 Image Builder Run Pipeline and Poll
  type: Arazzo
  url: arazzo/amazon-ec2-image-builder-run-pipeline-and-poll-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-ec2-image-builder/arazzo/amazon-ec2-image-builder-scan-image-and-review-findings-workflow.yml
  title: Amazon EC2 Image Builder Scan Image and Review Findings
  type: Arazzo
  url: arazzo/amazon-ec2-image-builder-scan-image-and-review-findings-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-ec2-image-builder/arazzo/amazon-ec2-image-builder-update-pipeline-and-run-workflow.yml
  title: Amazon EC2 Image Builder Update Pipeline and Run
  type: Arazzo
  url: arazzo/amazon-ec2-image-builder-update-pipeline-and-run-workflow.yml
- group: start
  title: ''
  type: Portal
  url: https://aws.amazon.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://aws.amazon.com/developer/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aws.amazon.com/imagebuilder/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aws.amazon.com/service-terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aws.amazon.com/privacy/
- group: operate
  title: ''
  type: Support
  url: https://aws.amazon.com/support/
- group: company
  title: ''
  type: Blog
  url: https://aws.amazon.com/blogs/compute/tag/ec2-image-builder/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aws
- group: start
  title: ''
  type: Console
  url: https://console.aws.amazon.com/imagebuilder/
- group: start
  title: ''
  type: Signup
  url: https://portal.aws.amazon.com/billing/signup
- group: start
  title: ''
  type: Login
  url: https://signin.aws.amazon.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://health.aws.amazon.com/health/status
- group: other
  title: ''
  type: KnowledgeCenter
  url: https://repost.aws/knowledge-center
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/user/AmazonWebServices
- group: operate
  title: ''
  type: StackOverflow
  url: https://stackoverflow.com/questions/tagged/ec2-image-builder
- group: operate
  title: ''
  type: Contact
  url: https://aws.amazon.com/contact-us/
- group: auth
  title: ''
  type: Security
  url: https://aws.amazon.com/security/
- group: auth
  title: ''
  type: Compliance
  url: https://aws.amazon.com/compliance/
- group: design
  href: https://artifacts.apis.io/amazon-ec2-image-builder/rules/amazon-ec2-image-builder-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/amazon-ec2-image-builder-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-ec2-image-builder/vocabulary/amazon-ec2-image-builder-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-ec2-image-builder-vocabulary.yaml
- group: build
  title: ''
  type: Integrations
  url: https://aws.amazon.com/marketplace
- group: commercial
  href: https://artifacts.apis.io/amazon-ec2-image-builder/terms/amazon-ec2-image-builder-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/amazon-ec2-image-builder-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/amazon-ec2-image-builder/compliance/amazon-ec2-image-builder-compliance.yml
  title: ''
  type: Attestations
  url: compliance/amazon-ec2-image-builder-compliance.yml
- group: other
  href: https://artifacts.apis.io/amazon-ec2-image-builder/eligibility/amazon-ec2-image-builder-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/amazon-ec2-image-builder-eligibility.yml
created: '2026-03-16'
description: EC2 Image Builder simplifies the building, testing, and deployment of Virtual Machine and container images for use on AWS or on-premises. It provides an automated pipeline to create and maintain secure, up-to-date server images without requiring scripting expertise.
examples:
- key_count: 2
  name: Ec2 Image Builder Account Aggregation Example
  slug: ec2-image-builder-account-aggregation-example
- key_count: 0
  name: Ec2 Image Builder Account Id Example
  slug: ec2-image-builder-account-id-example
- key_count: 0
  name: Ec2 Image Builder Account List Example
  slug: ec2-image-builder-account-list-example
- key_count: 2
  name: Ec2 Image Builder Additional Instance Configuration Example
  slug: ec2-image-builder-additional-instance-configuration-example
- key_count: 3
  name: Ec2 Image Builder Ami Distribution Configuration Example
  slug: ec2-image-builder-ami-distribution-configuration-example
- key_count: 3
  name: Ec2 Image Builder Ami Example
  slug: ec2-image-builder-ami-example
- key_count: 0
  name: Ec2 Image Builder Ami List Example
  slug: ec2-image-builder-ami-list-example
- key_count: 0
  name: Ec2 Image Builder Ami Name String Example
  slug: ec2-image-builder-ami-name-string-example
- key_count: 0
  name: Ec2 Image Builder Arn Example
  slug: ec2-image-builder-arn-example
- key_count: 0
  name: Ec2 Image Builder Boolean Example
  slug: ec2-image-builder-boolean-example
- key_count: 0
  name: Ec2 Image Builder Build Type Example
  slug: ec2-image-builder-build-type-example
- key_count: 0
  name: Ec2 Image Builder Call Rate Limit Exceeded Exception Example
  slug: ec2-image-builder-call-rate-limit-exceeded-exception-example
- key_count: 2
  name: Ec2 Image Builder Cancel Image Creation Request Example
  slug: ec2-image-builder-cancel-image-creation-request-example
- key_count: 3
  name: Ec2 Image Builder Cancel Image Creation Response Example
  slug: ec2-image-builder-cancel-image-creation-response-example
- key_count: 0
  name: Ec2 Image Builder Client Exception Example
  slug: ec2-image-builder-client-exception-example
- key_count: 0
  name: Ec2 Image Builder Client Token Example
  slug: ec2-image-builder-client-token-example
- key_count: 0
  name: Ec2 Image Builder Component Build Version Arn Example
  slug: ec2-image-builder-component-build-version-arn-example
- key_count: 2
  name: Ec2 Image Builder Component Configuration Example
  slug: ec2-image-builder-component-configuration-example
- key_count: 0
  name: Ec2 Image Builder Component Configuration List Example
  slug: ec2-image-builder-component-configuration-list-example
- key_count: 0
  name: Ec2 Image Builder Component Data Example
  slug: ec2-image-builder-component-data-example
- key_count: 3
  name: Ec2 Image Builder Component Example
  slug: ec2-image-builder-component-example
- key_count: 0
  name: Ec2 Image Builder Component Format Example
  slug: ec2-image-builder-component-format-example
- key_count: 0
  name: Ec2 Image Builder Component Parameter Description Example
  slug: ec2-image-builder-component-parameter-description-example
- key_count: 4
  name: Ec2 Image Builder Component Parameter Detail Example
  slug: ec2-image-builder-component-parameter-detail-example
- key_count: 0
  name: Ec2 Image Builder Component Parameter Detail List Example
  slug: ec2-image-builder-component-parameter-detail-list-example
- key_count: 2
  name: Ec2 Image Builder Component Parameter Example
  slug: ec2-image-builder-component-parameter-example
- key_count: 0
  name: Ec2 Image Builder Component Parameter List Example
  slug: ec2-image-builder-component-parameter-list-example
- key_count: 0
  name: Ec2 Image Builder Component Parameter Name Example
  slug: ec2-image-builder-component-parameter-name-example
- key_count: 0
  name: Ec2 Image Builder Component Parameter Type Example
  slug: ec2-image-builder-component-parameter-type-example
- key_count: 0
  name: Ec2 Image Builder Component Parameter Value Example
  slug: ec2-image-builder-component-parameter-value-example
- key_count: 0
  name: Ec2 Image Builder Component Parameter Value List Example
  slug: ec2-image-builder-component-parameter-value-list-example
- key_count: 2
  name: Ec2 Image Builder Component State Example
  slug: ec2-image-builder-component-state-example
- key_count: 0
  name: Ec2 Image Builder Component Status Example
  slug: ec2-image-builder-component-status-example
- key_count: 3
  name: Ec2 Image Builder Component Summary Example
  slug: ec2-image-builder-component-summary-example
- key_count: 0
  name: Ec2 Image Builder Component Summary List Example
  slug: ec2-image-builder-component-summary-list-example
- key_count: 0
  name: Ec2 Image Builder Component Type Example
  slug: ec2-image-builder-component-type-example
- key_count: 0
  name: Ec2 Image Builder Component Version Arn Example
  slug: ec2-image-builder-component-version-arn-example
- key_count: 0
  name: Ec2 Image Builder Component Version Arn Or Build Version Arn Example
  slug: ec2-image-builder-component-version-arn-or-build-version-arn-example
- key_count: 3
  name: Ec2 Image Builder Component Version Example
  slug: ec2-image-builder-component-version-example
- key_count: 0
  name: Ec2 Image Builder Component Version List Example
  slug: ec2-image-builder-component-version-list-example
- key_count: 3
  name: Ec2 Image Builder Container Distribution Configuration Example
  slug: ec2-image-builder-container-distribution-configuration-example
- key_count: 2
  name: Ec2 Image Builder Container Example
  slug: ec2-image-builder-container-example
- key_count: 0
  name: Ec2 Image Builder Container List Example
  slug: ec2-image-builder-container-list-example
- key_count: 0
  name: Ec2 Image Builder Container Recipe Arn Example
  slug: ec2-image-builder-container-recipe-arn-example
- key_count: 3
  name: Ec2 Image Builder Container Recipe Example
  slug: ec2-image-builder-container-recipe-example
- key_count: 3
  name: Ec2 Image Builder Container Recipe Summary Example
  slug: ec2-image-builder-container-recipe-summary-example
- key_count: 0
  name: Ec2 Image Builder Container Recipe Summary List Example
  slug: ec2-image-builder-container-recipe-summary-list-example
- key_count: 0
  name: Ec2 Image Builder Container Repository Service Example
  slug: ec2-image-builder-container-repository-service-example
- key_count: 0
  name: Ec2 Image Builder Container Type Example
  slug: ec2-image-builder-container-type-example
- key_count: 5
  name: Ec2 Image Builder Create Component Request Example
  slug: ec2-image-builder-create-component-request-example
- key_count: 3
  name: Ec2 Image Builder Create Component Response Example
  slug: ec2-image-builder-create-component-response-example
- key_count: 5
  name: Ec2 Image Builder Create Container Recipe Request Example
  slug: ec2-image-builder-create-container-recipe-request-example
- key_count: 3
  name: Ec2 Image Builder Create Container Recipe Response Example
  slug: ec2-image-builder-create-container-recipe-response-example
- key_count: 5
  name: Ec2 Image Builder Create Distribution Configuration Request Example
  slug: ec2-image-builder-create-distribution-configuration-request-example
- key_count: 3
  name: Ec2 Image Builder Create Distribution Configuration Response Example
  slug: ec2-image-builder-create-distribution-configuration-response-example
- key_count: 5
  name: Ec2 Image Builder Create Image Pipeline Request Example
  slug: ec2-image-builder-create-image-pipeline-request-example
- key_count: 3
  name: Ec2 Image Builder Create Image Pipeline Response Example
  slug: ec2-image-builder-create-image-pipeline-response-example
- key_count: 5
  name: Ec2 Image Builder Create Image Recipe Request Example
  slug: ec2-image-builder-create-image-recipe-request-example
- key_count: 3
  name: Ec2 Image Builder Create Image Recipe Response Example
  slug: ec2-image-builder-create-image-recipe-response-example
- key_count: 5
  name: Ec2 Image Builder Create Image Request Example
  slug: ec2-image-builder-create-image-request-example
- key_count: 3
  name: Ec2 Image Builder Create Image Response Example
  slug: ec2-image-builder-create-image-response-example
- key_count: 5
  name: Ec2 Image Builder Create Infrastructure Configuration Request Example
  slug: ec2-image-builder-create-infrastructure-configuration-request-example
- key_count: 3
  name: Ec2 Image Builder Create Infrastructure Configuration Response Example
  slug: ec2-image-builder-create-infrastructure-configuration-response-example
- key_count: 2
  name: Ec2 Image Builder Cvss Score Adjustment Example
  slug: ec2-image-builder-cvss-score-adjustment-example
- key_count: 0
  name: Ec2 Image Builder Cvss Score Adjustment List Example
  slug: ec2-image-builder-cvss-score-adjustment-list-example
- key_count: 3
  name: Ec2 Image Builder Cvss Score Details Example
  slug: ec2-image-builder-cvss-score-details-example
- key_count: 3
  name: Ec2 Image Builder Cvss Score Example
  slug: ec2-image-builder-cvss-score-example
- key_count: 0
  name: Ec2 Image Builder Cvss Score List Example
  slug: ec2-image-builder-cvss-score-list-example
- key_count: 0
  name: Ec2 Image Builder Date Time Example
  slug: ec2-image-builder-date-time-example
- key_count: 0
  name: Ec2 Image Builder Date Time Timestamp Example
  slug: ec2-image-builder-date-time-timestamp-example
- key_count: 0
  name: Ec2 Image Builder Delete Component Request Example
  slug: ec2-image-builder-delete-component-request-example
- key_count: 2
  name: Ec2 Image Builder Delete Component Response Example
  slug: ec2-image-builder-delete-component-response-example
- key_count: 0
  name: Ec2 Image Builder Delete Container Recipe Request Example
  slug: ec2-image-builder-delete-container-recipe-request-example
- key_count: 2
  name: Ec2 Image Builder Delete Container Recipe Response Example
  slug: ec2-image-builder-delete-container-recipe-response-example
- key_count: 0
  name: Ec2 Image Builder Delete Distribution Configuration Request Example
  slug: ec2-image-builder-delete-distribution-configuration-request-example
- key_count: 2
  name: Ec2 Image Builder Delete Distribution Configuration Response Example
  slug: ec2-image-builder-delete-distribution-configuration-response-example
- key_count: 0
  name: Ec2 Image Builder Delete Image Pipeline Request Example
  slug: ec2-image-builder-delete-image-pipeline-request-example
- key_count: 2
  name: Ec2 Image Builder Delete Image Pipeline Response Example
  slug: ec2-image-builder-delete-image-pipeline-response-example
- key_count: 0
  name: Ec2 Image Builder Delete Image Recipe Request Example
  slug: ec2-image-builder-delete-image-recipe-request-example
- key_count: 2
  name: Ec2 Image Builder Delete Image Recipe Response Example
  slug: ec2-image-builder-delete-image-recipe-response-example
- key_count: 0
  name: Ec2 Image Builder Delete Image Request Example
  slug: ec2-image-builder-delete-image-request-example
- key_count: 2
  name: Ec2 Image Builder Delete Image Response Example
  slug: ec2-image-builder-delete-image-response-example
- key_count: 0
  name: Ec2 Image Builder Delete Infrastructure Configuration Request Example
  slug: ec2-image-builder-delete-infrastructure-configuration-request-example
- key_count: 2
  name: Ec2 Image Builder Delete Infrastructure Configuration Response Example
  slug: ec2-image-builder-delete-infrastructure-configuration-response-example
- key_count: 0
  name: Ec2 Image Builder Disk Image Format Example
  slug: ec2-image-builder-disk-image-format-example
- key_count: 0
  name: Ec2 Image Builder Distribution Configuration Arn Example
  slug: ec2-image-builder-distribution-configuration-arn-example
- key_count: 4
  name: Ec2 Image Builder Distribution Configuration Example
  slug: ec2-image-builder-distribution-configuration-example
- key_count: 3
  name: Ec2 Image Builder Distribution Configuration Summary Example
  slug: ec2-image-builder-distribution-configuration-summary-example
- key_count: 0
  name: Ec2 Image Builder Distribution Configuration Summary List Example
  slug: ec2-image-builder-distribution-configuration-summary-list-example
- key_count: 4
  name: Ec2 Image Builder Distribution Example
  slug: ec2-image-builder-distribution-example
- key_count: 0
  name: Ec2 Image Builder Distribution List Example
  slug: ec2-image-builder-distribution-list-example
- key_count: 0
  name: Ec2 Image Builder Distribution Timeout Minutes Example
  slug: ec2-image-builder-distribution-timeout-minutes-example
- key_count: 0
  name: Ec2 Image Builder Docker File Template Example
  slug: ec2-image-builder-docker-file-template-example
- key_count: 3
  name: Ec2 Image Builder Ebs Instance Block Device Specification Example
  slug: ec2-image-builder-ebs-instance-block-device-specification-example
- key_count: 0
  name: Ec2 Image Builder Ebs Iops Integer Example
  slug: ec2-image-builder-ebs-iops-integer-example
- key_count: 0
  name: Ec2 Image Builder Ebs Volume Size Integer Example
  slug: ec2-image-builder-ebs-volume-size-integer-example
- key_count: 0
  name: Ec2 Image Builder Ebs Volume Throughput Example
  slug: ec2-image-builder-ebs-volume-throughput-example
- key_count: 0
  name: Ec2 Image Builder Ebs Volume Type Example
  slug: ec2-image-builder-ebs-volume-type-example
- key_count: 2
  name: Ec2 Image Builder Ecr Configuration Example
  slug: ec2-image-builder-ecr-configuration-example
- key_count: 0
  name: Ec2 Image Builder Empty String Example
  slug: ec2-image-builder-empty-string-example
- key_count: 4
  name: Ec2 Image Builder Fast Launch Configuration Example
  slug: ec2-image-builder-fast-launch-configuration-example
- key_count: 0
  name: Ec2 Image Builder Fast Launch Configuration List Example
  slug: ec2-image-builder-fast-launch-configuration-list-example
- key_count: 3
  name: Ec2 Image Builder Fast Launch Launch Template Specification Example
  slug: ec2-image-builder-fast-launch-launch-template-specification-example
- key_count: 1
  name: Ec2 Image Builder Fast Launch Snapshot Configuration Example
  slug: ec2-image-builder-fast-launch-snapshot-configuration-example
- key_count: 2
  name: Ec2 Image Builder Filter Example
  slug: ec2-image-builder-filter-example
- key_count: 0
  name: Ec2 Image Builder Filter List Example
  slug: ec2-image-builder-filter-list-example
- key_count: 0
  name: Ec2 Image Builder Filter Name Example
  slug: ec2-image-builder-filter-name-example
- key_count: 0
  name: Ec2 Image Builder Filter Value Example
  slug: ec2-image-builder-filter-value-example
- key_count: 0
  name: Ec2 Image Builder Filter Values Example
  slug: ec2-image-builder-filter-values-example
- key_count: 0
  name: Ec2 Image Builder Forbidden Exception Example
  slug: ec2-image-builder-forbidden-exception-example
- key_count: 0
  name: Ec2 Image Builder Get Component Policy Request Example
  slug: ec2-image-builder-get-component-policy-request-example
- key_count: 2
  name: Ec2 Image Builder Get Component Policy Response Example
  slug: ec2-image-builder-get-component-policy-response-example
- key_count: 0
  name: Ec2 Image Builder Get Component Request Example
  slug: ec2-image-builder-get-component-request-example
- key_count: 2
  name: Ec2 Image Builder Get Component Response Example
  slug: ec2-image-builder-get-component-response-example
- key_count: 0
  name: Ec2 Image Builder Get Container Recipe Policy Request Example
  slug: ec2-image-builder-get-container-recipe-policy-request-example
- key_count: 2
  name: Ec2 Image Builder Get Container Recipe Policy Response Example
  slug: ec2-image-builder-get-container-recipe-policy-response-example
- key_count: 0
  name: Ec2 Image Builder Get Container Recipe Request Example
  slug: ec2-image-builder-get-container-recipe-request-example
- key_count: 2
  name: Ec2 Image Builder Get Container Recipe Response Example
  slug: ec2-image-builder-get-container-recipe-response-example
- key_count: 0
  name: Ec2 Image Builder Get Distribution Configuration Request Example
  slug: ec2-image-builder-get-distribution-configuration-request-example
- key_count: 2
  name: Ec2 Image Builder Get Distribution Configuration Response Example
  slug: ec2-image-builder-get-distribution-configuration-response-example
- key_count: 0
  name: Ec2 Image Builder Get Image Pipeline Request Example
  slug: ec2-image-builder-get-image-pipeline-request-example
- key_count: 2
  name: Ec2 Image Builder Get Image Pipeline Response Example
  slug: ec2-image-builder-get-image-pipeline-response-example
- key_count: 0
  name: Ec2 Image Builder Get Image Policy Request Example
  slug: ec2-image-builder-get-image-policy-request-example
- key_count: 2
  name: Ec2 Image Builder Get Image Policy Response Example
  slug: ec2-image-builder-get-image-policy-response-example
- key_count: 0
  name: Ec2 Image Builder Get Image Recipe Policy Request Example
  slug: ec2-image-builder-get-image-recipe-policy-request-example
- key_count: 2
  name: Ec2 Image Builder Get Image Recipe Policy Response Example
  slug: ec2-image-builder-get-image-recipe-policy-response-example
- key_count: 0
  name: Ec2 Image Builder Get Image Recipe Request Example
  slug: ec2-image-builder-get-image-recipe-request-example
- key_count: 2
  name: Ec2 Image Builder Get Image Recipe Response Example
  slug: ec2-image-builder-get-image-recipe-response-example
- key_count: 0
  name: Ec2 Image Builder Get Image Request Example
  slug: ec2-image-builder-get-image-request-example
- key_count: 2
  name: Ec2 Image Builder Get Image Response Example
  slug: ec2-image-builder-get-image-response-example
- key_count: 0
  name: Ec2 Image Builder Get Infrastructure Configuration Request Example
  slug: ec2-image-builder-get-infrastructure-configuration-request-example
- key_count: 2
  name: Ec2 Image Builder Get Infrastructure Configuration Response Example
  slug: ec2-image-builder-get-infrastructure-configuration-response-example
- key_count: 0
  name: Ec2 Image Builder Get Workflow Execution Request Example
  slug: ec2-image-builder-get-workflow-execution-request-example
- key_count: 3
  name: Ec2 Image Builder Get Workflow Execution Response Example
  slug: ec2-image-builder-get-workflow-execution-response-example
- key_count: 0
  name: Ec2 Image Builder Get Workflow Step Execution Request Example
  slug: ec2-image-builder-get-workflow-step-execution-request-example
- key_count: 3
  name: Ec2 Image Builder Get Workflow Step Execution Response Example
  slug: ec2-image-builder-get-workflow-step-execution-response-example
- key_count: 0
  name: Ec2 Image Builder Http Put Response Hop Limit Example
  slug: ec2-image-builder-http-put-response-hop-limit-example
- key_count: 0
  name: Ec2 Image Builder Http Tokens Example
  slug: ec2-image-builder-http-tokens-example
- key_count: 0
  name: Ec2 Image Builder Idempotent Parameter Mismatch Exception Example
  slug: ec2-image-builder-idempotent-parameter-mismatch-exception-example
- key_count: 2
  name: Ec2 Image Builder Image Aggregation Example
  slug: ec2-image-builder-image-aggregation-example
- key_count: 0
  name: Ec2 Image Builder Image Build Message Example
  slug: ec2-image-builder-image-build-message-example
- key_count: 0
  name: Ec2 Image Builder Image Build Version Arn Example
  slug: ec2-image-builder-image-build-version-arn-example
- key_count: 0
  name: Ec2 Image Builder Image Builder Arn Example
  slug: ec2-image-builder-image-builder-arn-example
- key_count: 3
  name: Ec2 Image Builder Image Example
  slug: ec2-image-builder-image-example
- key_count: 2
  name: Ec2 Image Builder Image Package Example
  slug: ec2-image-builder-image-package-example
- key_count: 0
  name: Ec2 Image Builder Image Package List Example
  slug: ec2-image-builder-image-package-list-example
- key_count: 2
  name: Ec2 Image Builder Image Pipeline Aggregation Example
  slug: ec2-image-builder-image-pipeline-aggregation-example
- key_count: 0
  name: Ec2 Image Builder Image Pipeline Arn Example
  slug: ec2-image-builder-image-pipeline-arn-example
- key_count: 3
  name: Ec2 Image Builder Image Pipeline Example
  slug: ec2-image-builder-image-pipeline-example
- key_count: 0
  name: Ec2 Image Builder Image Pipeline List Example
  slug: ec2-image-builder-image-pipeline-list-example
- key_count: 0
  name: Ec2 Image Builder Image Recipe Arn Example
  slug: ec2-image-builder-image-recipe-arn-example
- key_count: 3
  name: Ec2 Image Builder Image Recipe Example
  slug: ec2-image-builder-image-recipe-example
- key_count: 3
  name: Ec2 Image Builder Image Recipe Summary Example
  slug: ec2-image-builder-image-recipe-summary-example
- key_count: 0
  name: Ec2 Image Builder Image Recipe Summary List Example
  slug: ec2-image-builder-image-recipe-summary-list-example
- key_count: 3
  name: Ec2 Image Builder Image Scan Finding Aggregation Example
  slug: ec2-image-builder-image-scan-finding-aggregation-example
- key_count: 0
  name: Ec2 Image Builder Image Scan Finding Aggregations List Example
  slug: ec2-image-builder-image-scan-finding-aggregations-list-example
- key_count: 3
  name: Ec2 Image Builder Image Scan Finding Example
  slug: ec2-image-builder-image-scan-finding-example
- key_count: 2
  name: Ec2 Image Builder Image Scan Findings Filter Example
  slug: ec2-image-builder-image-scan-findings-filter-example
- key_count: 0
  name: Ec2 Image Builder Image Scan Findings Filter List Example
  slug: ec2-image-builder-image-scan-findings-filter-list-example
- key_count: 0
  name: Ec2 Image Builder Image Scan Findings Filter Values Example
  slug: ec2-image-builder-image-scan-findings-filter-values-example
- key_count: 0
  name: Ec2 Image Builder Image Scan Findings List Example
  slug: ec2-image-builder-image-scan-findings-list-example
- key_count: 2
  name: Ec2 Image Builder Image Scan State Example
  slug: ec2-image-builder-image-scan-state-example
- key_count: 0
  name: Ec2 Image Builder Image Scan Status Example
  slug: ec2-image-builder-image-scan-status-example
- key_count: 2
  name: Ec2 Image Builder Image Scanning Configuration Example
  slug: ec2-image-builder-image-scanning-configuration-example
- key_count: 0
  name: Ec2 Image Builder Image Source Example
  slug: ec2-image-builder-image-source-example
- key_count: 2
  name: Ec2 Image Builder Image State Example
  slug: ec2-image-builder-image-state-example
- key_count: 0
  name: Ec2 Image Builder Image Status Example
  slug: ec2-image-builder-image-status-example
- key_count: 3
  name: Ec2 Image Builder Image Summary Example
  slug: ec2-image-builder-image-summary-example
- key_count: 0
  name: Ec2 Image Builder Image Summary List Example
  slug: ec2-image-builder-image-summary-list-example
- key_count: 2
  name: Ec2 Image Builder Image Tests Configuration Example
  slug: ec2-image-builder-image-tests-configuration-example
- key_count: 0
  name: Ec2 Image Builder Image Tests Timeout Minutes Example
  slug: ec2-image-builder-image-tests-timeout-minutes-example
- key_count: 0
  name: Ec2 Image Builder Image Type Example
  slug: ec2-image-builder-image-type-example
- key_count: 0
  name: Ec2 Image Builder Image Version Arn Example
  slug: ec2-image-builder-image-version-arn-example
- key_count: 0
  name: Ec2 Image Builder Image Version Arn Or Build Version Arn Example
  slug: ec2-image-builder-image-version-arn-or-build-version-arn-example
- key_count: 3
  name: Ec2 Image Builder Image Version Example
  slug: ec2-image-builder-image-version-example
- key_count: 0
  name: Ec2 Image Builder Image Version List Example
  slug: ec2-image-builder-image-version-list-example
- key_count: 5
  name: Ec2 Image Builder Import Component Request Example
  slug: ec2-image-builder-import-component-request-example
- key_count: 3
  name: Ec2 Image Builder Import Component Response Example
  slug: ec2-image-builder-import-component-response-example
- key_count: 5
  name: Ec2 Image Builder Import Vm Image Request Example
  slug: ec2-image-builder-import-vm-image-request-example
- key_count: 3
  name: Ec2 Image Builder Import Vm Image Response Example
  slug: ec2-image-builder-import-vm-image-response-example
- key_count: 0
  name: Ec2 Image Builder Infrastructure Configuration Arn Example
  slug: ec2-image-builder-infrastructure-configuration-arn-example
- key_count: 3
  name: Ec2 Image Builder Infrastructure Configuration Example
  slug: ec2-image-builder-infrastructure-configuration-example
- key_count: 3
  name: Ec2 Image Builder Infrastructure Configuration Summary Example
  slug: ec2-image-builder-infrastructure-configuration-summary-example
- key_count: 0
  name: Ec2 Image Builder Infrastructure Configuration Summary List Example
  slug: ec2-image-builder-infrastructure-configuration-summary-list-example
- key_count: 0
  name: Ec2 Image Builder Inline Component Data Example
  slug: ec2-image-builder-inline-component-data-example
- key_count: 0
  name: Ec2 Image Builder Inline Docker File Template Example
  slug: ec2-image-builder-inline-docker-file-template-example
- key_count: 1
  name: Ec2 Image Builder Inspector Score Details Example
  slug: ec2-image-builder-inspector-score-details-example
- key_count: 3
  name: Ec2 Image Builder Instance Block Device Mapping Example
  slug: ec2-image-builder-instance-block-device-mapping-example
- key_count: 0
  name: Ec2 Image Builder Instance Block Device Mappings Example
  slug: ec2-image-builder-instance-block-device-mappings-example
- key_count: 2
  name: Ec2 Image Builder Instance Configuration Example
  slug: ec2-image-builder-instance-configuration-example
- key_count: 2
  name: Ec2 Image Builder Instance Metadata Options Example
  slug: ec2-image-builder-instance-metadata-options-example
- key_count: 0
  name: Ec2 Image Builder Instance Profile Name Type Example
  slug: ec2-image-builder-instance-profile-name-type-example
- key_count: 0
  name: Ec2 Image Builder Instance Type Example
  slug: ec2-image-builder-instance-type-example
- key_count: 0
  name: Ec2 Image Builder Instance Type List Example
  slug: ec2-image-builder-instance-type-list-example
- key_count: 0
  name: Ec2 Image Builder Invalid Pagination Token Exception Example
  slug: ec2-image-builder-invalid-pagination-token-exception-example
- key_count: 0
  name: Ec2 Image Builder Invalid Parameter Combination Exception Example
  slug: ec2-image-builder-invalid-parameter-combination-exception-example
- key_count: 0
  name: Ec2 Image Builder Invalid Parameter Exception Example
  slug: ec2-image-builder-invalid-parameter-exception-example
- key_count: 0
  name: Ec2 Image Builder Invalid Parameter Value Exception Example
  slug: ec2-image-builder-invalid-parameter-value-exception-example
- key_count: 0
  name: Ec2 Image Builder Invalid Request Exception Example
  slug: ec2-image-builder-invalid-request-exception-example
- key_count: 0
  name: Ec2 Image Builder Invalid Version Number Exception Example
  slug: ec2-image-builder-invalid-version-number-exception-example
- key_count: 3
  name: Ec2 Image Builder Launch Permission Configuration Example
  slug: ec2-image-builder-launch-permission-configuration-example
- key_count: 3
  name: Ec2 Image Builder Launch Template Configuration Example
  slug: ec2-image-builder-launch-template-configuration-example
- key_count: 0
  name: Ec2 Image Builder Launch Template Configuration List Example
  slug: ec2-image-builder-launch-template-configuration-list-example
- key_count: 0
  name: Ec2 Image Builder Launch Template Id Example
  slug: ec2-image-builder-launch-template-id-example
- key_count: 0
  name: Ec2 Image Builder License Configuration Arn Example
  slug: ec2-image-builder-license-configuration-arn-example
- key_count: 0
  name: Ec2 Image Builder License Configuration Arn List Example
  slug: ec2-image-builder-license-configuration-arn-list-example
- key_count: 3
  name: Ec2 Image Builder List Component Build Versions Request Example
  slug: ec2-image-builder-list-component-build-versions-request-example
- key_count: 3
  name: Ec2 Image Builder List Component Build Versions Response Example
  slug: ec2-image-builder-list-component-build-versions-response-example
- key_count: 3
  name: Ec2 Image Builder List Components Request Example
  slug: ec2-image-builder-list-components-request-example
- key_count: 3
  name: Ec2 Image Builder List Components Response Example
  slug: ec2-image-builder-list-components-response-example
- key_count: 3
  name: Ec2 Image Builder List Container Recipes Request Example
  slug: ec2-image-builder-list-container-recipes-request-example
- key_count: 3
  name: Ec2 Image Builder List Container Recipes Response Example
  slug: ec2-image-builder-list-container-recipes-response-example
- key_count: 3
  name: Ec2 Image Builder List Distribution Configurations Request Example
  slug: ec2-image-builder-list-distribution-configurations-request-example
- key_count: 3
  name: Ec2 Image Builder List Distribution Configurations Response Example
  slug: ec2-image-builder-list-distribution-configurations-response-example
- key_count: 4
  name: Ec2 Image Builder List Image Build Versions Request Example
  slug: ec2-image-builder-list-image-build-versions-request-example
- key_count: 3
  name: Ec2 Image Builder List Image Build Versions Response Example
  slug: ec2-image-builder-list-image-build-versions-response-example
- key_count: 3
  name: Ec2 Image Builder List Image Packages Request Example
  slug: ec2-image-builder-list-image-packages-request-example
- key_count: 3
  name: Ec2 Image Builder List Image Packages Response Example
  slug: ec2-image-builder-list-image-packages-response-example
- key_count: 4
  name: Ec2 Image Builder List Image Pipeline Images Request Example
  slug: ec2-image-builder-list-image-pipeline-images-request-example
- key_count: 3
  name: Ec2 Image Builder List Image Pipeline Images Response Example
  slug: ec2-image-builder-list-image-pipeline-images-response-example
- key_count: 3
  name: Ec2 Image Builder List Image Pipelines Request Example
  slug: ec2-image-builder-list-image-pipelines-request-example
- key_count: 3
  name: Ec2 Image Builder List Image Pipelines Response Example
  slug: ec2-image-builder-list-image-pipelines-response-example
- key_count: 3
  name: Ec2 Image Builder List Image Recipes Request Example
  slug: ec2-image-builder-list-image-recipes-request-example
- key_count: 3
  name: Ec2 Image Builder List Image Recipes Response Example
  slug: ec2-image-builder-list-image-recipes-response-example
- key_count: 2
  name: Ec2 Image Builder List Image Scan Finding Aggregations Request Example
  slug: ec2-image-builder-list-image-scan-finding-aggregations-request-example
- key_count: 3
  name: Ec2 Image Builder List Image Scan Finding Aggregations Response Example
  slug: ec2-image-builder-list-image-scan-finding-aggregations-response-example
- key_count: 3
  name: Ec2 Image Builder List Image Scan Findings Request Example
  slug: ec2-image-builder-list-image-scan-findings-request-example
- key_count: 3
  name: Ec2 Image Builder List Image Scan Findings Response Example
  slug: ec2-image-builder-list-image-scan-findings-response-example
- key_count: 3
  name: Ec2 Image Builder List Images Request Example
  slug: ec2-image-builder-list-images-request-example
- key_count: 3
  name: Ec2 Image Builder List Images Response Example
  slug: ec2-image-builder-list-images-response-example
- key_count: 3
  name: Ec2 Image Builder List Infrastructure Configurations Request Example
  slug: ec2-image-builder-list-infrastructure-configurations-request-example
- key_count: 3
  name: Ec2 Image Builder List Infrastructure Configurations Response Example
  slug: ec2-image-builder-list-infrastructure-configurations-response-example
- key_count: 0
  name: Ec2 Image Builder List Tags For Resource Request Example
  slug: ec2-image-builder-list-tags-for-resource-request-example
- key_count: 1
  name: Ec2 Image Builder List Tags For Resource Response Example
  slug: ec2-image-builder-list-tags-for-resource-response-example
- key_count: 3
  name: Ec2 Image Builder List Workflow Executions Request Example
  slug: ec2-image-builder-list-workflow-executions-request-example
- key_count: 3
  name: Ec2 Image Builder List Workflow Executions Response Example
  slug: ec2-image-builder-list-workflow-executions-response-example
- key_count: 3
  name: Ec2 Image Builder List Workflow Step Executions Request Example
  slug: ec2-image-builder-list-workflow-step-executions-request-example
- key_count: 3
  name: Ec2 Image Builder List Workflow Step Executions Response Example
  slug: ec2-image-builder-list-workflow-step-executions-response-example
- key_count: 1
  name: Ec2 Image Builder Logging Example
  slug: ec2-image-builder-logging-example
- key_count: 0
  name: Ec2 Image Builder Max Parallel Launches Example
  slug: ec2-image-builder-max-parallel-launches-example
- key_count: 0
  name: Ec2 Image Builder Non Empty String Example
  slug: ec2-image-builder-non-empty-string-example
- key_count: 0
  name: Ec2 Image Builder Non Empty String List Example
  slug: ec2-image-builder-non-empty-string-list-example
- key_count: 0
  name: Ec2 Image Builder Non Negative Double Example
  slug: ec2-image-builder-non-negative-double-example
- key_count: 0
  name: Ec2 Image Builder Nullable Boolean Example
  slug: ec2-image-builder-nullable-boolean-example
- key_count: 0
  name: Ec2 Image Builder Organization Arn Example
  slug: ec2-image-builder-organization-arn-example
- key_count: 0
  name: Ec2 Image Builder Organization Arn List Example
  slug: ec2-image-builder-organization-arn-list-example
- key_count: 0
  name: Ec2 Image Builder Organizational Unit Arn Example
  slug: ec2-image-builder-organizational-unit-arn-example
- key_count: 0
  name: Ec2 Image Builder Organizational Unit Arn List Example
  slug: ec2-image-builder-organizational-unit-arn-list-example
- key_count: 0
  name: Ec2 Image Builder Os Version Example
  slug: ec2-image-builder-os-version-example
- key_count: 0
  name: Ec2 Image Builder Os Version List Example
  slug: ec2-image-builder-os-version-list-example
- key_count: 2
  name: Ec2 Image Builder Output Resources Example
  slug: ec2-image-builder-output-resources-example
- key_count: 0
  name: Ec2 Image Builder Ownership Example
  slug: ec2-image-builder-ownership-example
- key_count: 0
  name: Ec2 Image Builder Package Architecture Example
  slug: ec2-image-builder-package-architecture-example
- key_count: 0
  name: Ec2 Image Builder Package Epoch Example
  slug: ec2-image-builder-package-epoch-example
- key_count: 4
  name: Ec2 Image Builder Package Vulnerability Details Example
  slug: ec2-image-builder-package-vulnerability-details-example
- key_count: 0
  name: Ec2 Image Builder Pagination Token Example
  slug: ec2-image-builder-pagination-token-example
- key_count: 0
  name: Ec2 Image Builder Pipeline Execution Start Condition Example
  slug: ec2-image-builder-pipeline-execution-start-condition-example
- key_count: 0
  name: Ec2 Image Builder Pipeline Status Example
  slug: ec2-image-builder-pipeline-status-example
- key_count: 0
  name: Ec2 Image Builder Platform Example
  slug: ec2-image-builder-platform-example
- key_count: 2
  name: Ec2 Image Builder Put Component Policy Request Example
  slug: ec2-image-builder-put-component-policy-request-example
- key_count: 2
  name: Ec2 Image Builder Put Component Policy Response Example
  slug: ec2-image-builder-put-component-policy-response-example
- key_count: 2
  name: Ec2 Image Builder Put Container Recipe Policy Request Example
  slug: ec2-image-builder-put-container-recipe-policy-request-example
- key_count: 2
  name: Ec2 Image Builder Put Container Recipe Policy Response Example
  slug: ec2-image-builder-put-container-recipe-policy-response-example
- key_count: 2
  name: Ec2 Image Builder Put Image Policy Request Example
  slug: ec2-image-builder-put-image-policy-request-example
- key_count: 2
  name: Ec2 Image Builder Put Image Policy Response Example
  slug: ec2-image-builder-put-image-policy-response-example
- key_count: 2
  name: Ec2 Image Builder Put Image Recipe Policy Request Example
  slug: ec2-image-builder-put-image-recipe-policy-request-example
- key_count: 2
  name: Ec2 Image Builder Put Image Recipe Policy Response Example
  slug: ec2-image-builder-put-image-recipe-policy-response-example
- key_count: 0
  name: Ec2 Image Builder Region List Example
  slug: ec2-image-builder-region-list-example
- key_count: 1
  name: Ec2 Image Builder Remediation Example
  slug: ec2-image-builder-remediation-example
- key_count: 2
  name: Ec2 Image Builder Remediation Recommendation Example
  slug: ec2-image-builder-remediation-recommendation-example
- key_count: 0
  name: Ec2 Image Builder Resource Already Exists Exception Example
  slug: ec2-image-builder-resource-already-exists-exception-example
- key_count: 0
  name: Ec2 Image Builder Resource Dependency Exception Example
  slug: ec2-image-builder-resource-dependency-exception-example
- key_count: 0
  name: Ec2 Image Builder Resource In Use Exception Example
  slug: ec2-image-builder-resource-in-use-exception-example
- key_count: 0
  name: Ec2 Image Builder Resource Name Example
  slug: ec2-image-builder-resource-name-example
- key_count: 0
  name: Ec2 Image Builder Resource Not Found Exception Example
  slug: ec2-image-builder-resource-not-found-exception-example
- key_count: 0
  name: Ec2 Image Builder Resource Policy Document Example
  slug: ec2-image-builder-resource-policy-document-example
- key_count: 0
  name: Ec2 Image Builder Resource Tag Map Example
  slug: ec2-image-builder-resource-tag-map-example
- key_count: 0
  name: Ec2 Image Builder Restricted Integer Example
  slug: ec2-image-builder-restricted-integer-example
- key_count: 4
  name: Ec2 Image Builder S3 Export Configuration Example
  slug: ec2-image-builder-s3-export-configuration-example
- key_count: 2
  name: Ec2 Image Builder S3 Logs Example
  slug: ec2-image-builder-s3-logs-example
- key_count: 3
  name: Ec2 Image Builder Schedule Example
  slug: ec2-image-builder-schedule-example
- key_count: 0
  name: Ec2 Image Builder Security Group Ids Example
  slug: ec2-image-builder-security-group-ids-example
- key_count: 0
  name: Ec2 Image Builder Service Exception Example
  slug: ec2-image-builder-service-exception-example
- key_count: 0
  name: Ec2 Image Builder Service Quota Exceeded Exception Example
  slug: ec2-image-builder-service-quota-exceeded-exception-example
- key_count: 0
  name: Ec2 Image Builder Service Unavailable Exception Example
  slug: ec2-image-builder-service-unavailable-exception-example
- key_count: 0
  name: Ec2 Image Builder Severity Count Number Example
  slug: ec2-image-builder-severity-count-number-example
- key_count: 3
  name: Ec2 Image Builder Severity Counts Example
  slug: ec2-image-builder-severity-counts-example
- key_count: 0
  name: Ec2 Image Builder Sns Topic Arn Example
  slug: ec2-image-builder-sns-topic-arn-example
- key_count: 0
  name: Ec2 Image Builder Source Layer Hash Example
  slug: ec2-image-builder-source-layer-hash-example
- key_count: 2
  name: Ec2 Image Builder Start Image Pipeline Execution Request Example
  slug: ec2-image-builder-start-image-pipeline-execution-request-example
- key_count: 3
  name: Ec2 Image Builder Start Image Pipeline Execution Response Example
  slug: ec2-image-builder-start-image-pipeline-execution-response-example
- key_count: 0
  name: Ec2 Image Builder String List Example
  slug: ec2-image-builder-string-list-example
- key_count: 1
  name: Ec2 Image Builder Systems Manager Agent Example
  slug: ec2-image-builder-systems-manager-agent-example
- key_count: 0
  name: Ec2 Image Builder Tag Key Example
  slug: ec2-image-builder-tag-key-example
- key_count: 0
  name: Ec2 Image Builder Tag Key List Example
  slug: ec2-image-builder-tag-key-list-example
- key_count: 0
  name: Ec2 Image Builder Tag Map Example
  slug: ec2-image-builder-tag-map-example
- key_count: 1
  name: Ec2 Image Builder Tag Resource Request Example
  slug: ec2-image-builder-tag-resource-request-example
- key_count: 0
  name: Ec2 Image Builder Tag Resource Response Example
  slug: ec2-image-builder-tag-resource-response-example
- key_count: 0
  name: Ec2 Image Builder Tag Value Example
  slug: ec2-image-builder-tag-value-example
- key_count: 2
  name: Ec2 Image Builder Target Container Repository Example
  slug: ec2-image-builder-target-container-repository-example
- key_count: 0
  name: Ec2 Image Builder Target Resource Count Example
  slug: ec2-image-builder-target-resource-count-example
- key_count: 0
  name: Ec2 Image Builder Timezone Example
  slug: ec2-image-builder-timezone-example
- key_count: 0
  name: Ec2 Image Builder Untag Resource Request Example
  slug: ec2-image-builder-untag-resource-request-example
- key_count: 0
  name: Ec2 Image Builder Untag Resource Response Example
  slug: ec2-image-builder-untag-resource-response-example
- key_count: 4
  name: Ec2 Image Builder Update Distribution Configuration Request Example
  slug: ec2-image-builder-update-distribution-configuration-request-example
- key_count: 3
  name: Ec2 Image Builder Update Distribution Configuration Response Example
  slug: ec2-image-builder-update-distribution-configuration-response-example
- key_count: 5
  name: Ec2 Image Builder Update Image Pipeline Request Example
  slug: ec2-image-builder-update-image-pipeline-request-example
- key_count: 3
  name: Ec2 Image Builder Update Image Pipeline Response Example
  slug: ec2-image-builder-update-image-pipeline-response-example
- key_count: 5
  name: Ec2 Image Builder Update Infrastructure Configuration Request Example
  slug: ec2-image-builder-update-infrastructure-configuration-request-example
- key_count: 3
  name: Ec2 Image Builder Update Infrastructure Configuration Response Example
  slug: ec2-image-builder-update-infrastructure-configuration-response-example
- key_count: 0
  name: Ec2 Image Builder Uri Example
  slug: ec2-image-builder-uri-example
- key_count: 0
  name: Ec2 Image Builder User Data Override Example
  slug: ec2-image-builder-user-data-override-example
- key_count: 0
  name: Ec2 Image Builder Version Number Example
  slug: ec2-image-builder-version-number-example
- key_count: 2
  name: Ec2 Image Builder Vulnerability Id Aggregation Example
  slug: ec2-image-builder-vulnerability-id-aggregation-example
- key_count: 0
  name: Ec2 Image Builder Vulnerability Id Example
  slug: ec2-image-builder-vulnerability-id-example
- key_count: 0
  name: Ec2 Image Builder Vulnerability Id List Example
  slug: ec2-image-builder-vulnerability-id-list-example
- key_count: 3
  name: Ec2 Image Builder Vulnerable Package Example
  slug: ec2-image-builder-vulnerable-package-example
- key_count: 0
  name: Ec2 Image Builder Vulnerable Package List Example
  slug: ec2-image-builder-vulnerable-package-list-example
- key_count: 0
  name: Ec2 Image Builder Workflow Build Version Arn Example
  slug: ec2-image-builder-workflow-build-version-arn-example
- key_count: 0
  name: Ec2 Image Builder Workflow Execution Id Example
  slug: ec2-image-builder-workflow-execution-id-example
- key_count: 0
  name: Ec2 Image Builder Workflow Execution Message Example
  slug: ec2-image-builder-workflow-execution-message-example
- key_count: 3
  name: Ec2 Image Builder Workflow Execution Metadata Example
  slug: ec2-image-builder-workflow-execution-metadata-example
- key_count: 0
  name: Ec2 Image Builder Workflow Execution Status Example
  slug: ec2-image-builder-workflow-execution-status-example
- key_count: 0
  name: Ec2 Image Builder Workflow Executions List Example
  slug: ec2-image-builder-workflow-executions-list-example
- key_count: 0
  name: Ec2 Image Builder Workflow Step Action Example
  slug: ec2-image-builder-workflow-step-action-example
- key_count: 0
  name: Ec2 Image Builder Workflow Step Count Example
  slug: ec2-image-builder-workflow-step-count-example
- key_count: 0
  name: Ec2 Image Builder Workflow Step Description Example
  slug: ec2-image-builder-workflow-step-description-example
- key_count: 0
  name: Ec2 Image Builder Workflow Step Execution Id Example
  slug: ec2-image-builder-workflow-step-execution-id-example
- key_count: 0
  name: Ec2 Image Builder Workflow Step Execution Rollback Status Example
  slug: ec2-image-builder-workflow-step-execution-rollback-status-example
- key_count: 0
  name: Ec2 Image Builder Workflow Step Execution Status Example
  slug: ec2-image-builder-workflow-step-execution-status-example
- key_count: 0
  name: Ec2 Image Builder Workflow Step Executions List Example
  slug: ec2-image-builder-workflow-step-executions-list-example
- key_count: 0
  name: Ec2 Image Builder Workflow Step Inputs Example
  slug: ec2-image-builder-workflow-step-inputs-example
- key_count: 0
  name: Ec2 Image Builder Workflow Step Message Example
  slug: ec2-image-builder-workflow-step-message-example
- key_count: 3
  name: Ec2 Image Builder Workflow Step Metadata Example
  slug: ec2-image-builder-workflow-step-metadata-example
- key_count: 0
  name: Ec2 Image Builder Workflow Step Name Example
  slug: ec2-image-builder-workflow-step-name-example
- key_count: 0
  name: Ec2 Image Builder Workflow Step Outputs Example
  slug: ec2-image-builder-workflow-step-outputs-example
- key_count: 0
  name: Ec2 Image Builder Workflow Step Timeout Seconds Integer Example
  slug: ec2-image-builder-workflow-step-timeout-seconds-integer-example
- key_count: 0
  name: Ec2 Image Builder Workflow Type Example
  slug: ec2-image-builder-workflow-type-example
features:
- description: Define end-to-end image creation workflows with build, test, and distribution phases without scripting expertise.
  name: Automated Image Pipelines
- description: Compose reusable image definitions from components including OS, software packages, and custom scripts.
  name: Image Recipes
- description: Catalog of pre-built AWS-managed and custom components for common software installation and configuration tasks.
  name: Component Library
- description: Run automated tests on images before distribution to validate software, security, and compliance requirements.
  name: Automated Testing
- description: Automatically distribute approved images to multiple AWS regions with configurable permissions.
  name: Multi-Region Distribution
- description: Build, test, and publish container images to Amazon ECR alongside traditional AMI workflows.
  name: Container Image Support
- description: Built-in support for CIS Benchmarks and DISA STIG security hardening standards for compliance.
  name: CIS and STIG Hardening
- description: Automatically rebuild images on a schedule to incorporate OS patches and security updates.
  name: Scheduled Builds
finops:
- has_sources: true
  method: derived
  name: Amazon EC2 Image Builder Finops
  primary_unit: ''
  service_category: ''
  slug: amazon-ec2-image-builder-finops
  template: true
image: https://a0.awsstatic.com/libra-css/images/logos/aws_logo_smile_1200x630.png
integrations:
- description: Produces AMIs that can be launched as EC2 instances across regions and accounts.
  name: Amazon EC2
- description: Publishes container images to ECR repositories as part of container image build pipelines.
  name: Amazon ECR
- description: Uses SSM Agent for image build and test execution on temporary build instances.
  name: AWS Systems Manager
- description: Integrates with Amazon Inspector for automated vulnerability scanning of built images.
  name: Amazon Inspector
- description: Encrypts AMIs and snapshots using KMS customer-managed keys during distribution.
  name: AWS Key Management Service
- description: Logs all Image Builder API calls for auditing and compliance tracking.
  name: AWS CloudTrail
json_schemas:
- name: CancelImageCreationRequest
  property_count: 2
  slug: amazon-ec2-image-builder-cancel-image-creation-request
- name: CancelImageCreationResponse
  property_count: 3
  slug: amazon-ec2-image-builder-cancel-image-creation-response
- name: CreateComponentRequest
  property_count: 12
  slug: amazon-ec2-image-builder-create-component-request
- name: CreateComponentResponse
  property_count: 4
  slug: amazon-ec2-image-builder-create-component-response
- name: CreateContainerRecipeRequest
  property_count: 17
  slug: amazon-ec2-image-builder-create-container-recipe-request
- name: CreateContainerRecipeResponse
  property_count: 4
  slug: amazon-ec2-image-builder-create-container-recipe-response
- name: CreateDistributionConfigurationRequest
  property_count: 6
  slug: amazon-ec2-image-builder-create-distribution-configuration-request
- name: CreateDistributionConfigurationResponse
  property_count: 3
  slug: amazon-ec2-image-builder-create-distribution-configuration-response
- name: CreateImagePipelineRequest
  property_count: 18
  slug: amazon-ec2-image-builder-create-image-pipeline-request
- name: CreateImagePipelineResponse
  property_count: 3
  slug: amazon-ec2-image-builder-create-image-pipeline-response
- name: CreateImageRecipeRequest
  property_count: 13
  slug: amazon-ec2-image-builder-create-image-recipe-request
- name: CreateImageRecipeResponse
  property_count: 4
  slug: amazon-ec2-image-builder-create-image-recipe-response
- name: CreateImageRequest
  property_count: 12
  slug: amazon-ec2-image-builder-create-image-request
- name: CreateImageResponse
  property_count: 4
  slug: amazon-ec2-image-builder-create-image-response
- name: CreateInfrastructureConfigurationRequest
  property_count: 18
  slug: amazon-ec2-image-builder-create-infrastructure-configuration-request
- name: CreateInfrastructureConfigurationResponse
  property_count: 3
  slug: amazon-ec2-image-builder-create-infrastructure-configuration-response
- name: CreateLifecyclePolicyRequest
  property_count: 10
  slug: amazon-ec2-image-builder-create-lifecycle-policy-request
- name: CreateWorkflowRequest
  property_count: 11
  slug: amazon-ec2-image-builder-create-workflow-request
- name: DeleteComponentRequest
  property_count: 1
  slug: amazon-ec2-image-builder-delete-component-request
- name: DeleteComponentResponse
  property_count: 2
  slug: amazon-ec2-image-builder-delete-component-response
- name: DeleteContainerRecipeRequest
  property_count: 1
  slug: amazon-ec2-image-builder-delete-container-recipe-request
- name: DeleteContainerRecipeResponse
  property_count: 2
  slug: amazon-ec2-image-builder-delete-container-recipe-response
- name: DeleteDistributionConfigurationRequest
  property_count: 1
  slug: amazon-ec2-image-builder-delete-distribution-configuration-request
- name: DeleteDistributionConfigurationResponse
  property_count: 2
  slug: amazon-ec2-image-builder-delete-distribution-configuration-response
- name: DeleteImagePipelineRequest
  property_count: 1
  slug: amazon-ec2-image-builder-delete-image-pipeline-request
- name: DeleteImagePipelineResponse
  property_count: 2
  slug: amazon-ec2-image-builder-delete-image-pipeline-response
- name: DeleteImageRecipeRequest
  property_count: 1
  slug: amazon-ec2-image-builder-delete-image-recipe-request
- name: DeleteImageRecipeResponse
  property_count: 2
  slug: amazon-ec2-image-builder-delete-image-recipe-response
- name: DeleteImageRequest
  property_count: 1
  slug: amazon-ec2-image-builder-delete-image-request
- name: DeleteImageResponse
  property_count: 2
  slug: amazon-ec2-image-builder-delete-image-response
- name: DeleteInfrastructureConfigurationRequest
  property_count: 1
  slug: amazon-ec2-image-builder-delete-infrastructure-configuration-request
- name: DeleteInfrastructureConfigurationResponse
  property_count: 2
  slug: amazon-ec2-image-builder-delete-infrastructure-configuration-response
- name: DistributeImageRequest
  property_count: 6
  slug: amazon-ec2-image-builder-distribute-image-request
- name: GetComponentPolicyRequest
  property_count: 1
  slug: amazon-ec2-image-builder-get-component-policy-request
- name: GetComponentPolicyResponse
  property_count: 2
  slug: amazon-ec2-image-builder-get-component-policy-response
- name: GetComponentRequest
  property_count: 1
  slug: amazon-ec2-image-builder-get-component-request
- name: GetComponentResponse
  property_count: 3
  slug: amazon-ec2-image-builder-get-component-response
- name: GetContainerRecipePolicyRequest
  property_count: 1
  slug: amazon-ec2-image-builder-get-container-recipe-policy-request
- name: GetContainerRecipePolicyResponse
  property_count: 2
  slug: amazon-ec2-image-builder-get-container-recipe-policy-response
- name: GetContainerRecipeRequest
  property_count: 1
  slug: amazon-ec2-image-builder-get-container-recipe-request
- name: GetContainerRecipeResponse
  property_count: 3
  slug: amazon-ec2-image-builder-get-container-recipe-response
- name: GetDistributionConfigurationRequest
  property_count: 1
  slug: amazon-ec2-image-builder-get-distribution-configuration-request
- name: GetDistributionConfigurationResponse
  property_count: 2
  slug: amazon-ec2-image-builder-get-distribution-configuration-response
- name: GetImagePolicyRequest
  property_count: 1
  slug: amazon-ec2-image-builder-get-image-policy-request
- name: GetImagePolicyResponse
  property_count: 2
  slug: amazon-ec2-image-builder-get-image-policy-response
- name: GetImageRecipePolicyRequest
  property_count: 1
  slug: amazon-ec2-image-builder-get-image-recipe-policy-request
- name: GetImageRecipePolicyResponse
  property_count: 2
  slug: amazon-ec2-image-builder-get-image-recipe-policy-response
- name: GetImageRecipeRequest
  property_count: 1
  slug: amazon-ec2-image-builder-get-image-recipe-request
- name: GetImageRecipeResponse
  property_count: 3
  slug: amazon-ec2-image-builder-get-image-recipe-response
- name: GetImageRequest
  property_count: 1
  slug: amazon-ec2-image-builder-get-image-request
- name: GetImageResponse
  property_count: 3
  slug: amazon-ec2-image-builder-get-image-response
- name: GetInfrastructureConfigurationRequest
  property_count: 1
  slug: amazon-ec2-image-builder-get-infrastructure-configuration-request
- name: GetInfrastructureConfigurationResponse
  property_count: 2
  slug: amazon-ec2-image-builder-get-infrastructure-configuration-response
- name: GetWorkflowExecutionRequest
  property_count: 1
  slug: amazon-ec2-image-builder-get-workflow-execution-request
- name: GetWorkflowExecutionResponse
  property_count: 14
  slug: amazon-ec2-image-builder-get-workflow-execution-response
- name: GetWorkflowStepExecutionRequest
  property_count: 1
  slug: amazon-ec2-image-builder-get-workflow-step-execution-request
- name: GetWorkflowStepExecutionResponse
  property_count: 19
  slug: amazon-ec2-image-builder-get-workflow-step-execution-response
- name: ImportComponentRequest
  property_count: 12
  slug: amazon-ec2-image-builder-import-component-request
- name: ImportComponentResponse
  property_count: 3
  slug: amazon-ec2-image-builder-import-component-response
- name: ImportDiskImageRequest
  property_count: 13
  slug: amazon-ec2-image-builder-import-disk-image-request
- name: ImportVmImageRequest
  property_count: 9
  slug: amazon-ec2-image-builder-import-vm-image-request
- name: ImportVmImageResponse
  property_count: 3
  slug: amazon-ec2-image-builder-import-vm-image-response
- name: ListComponentBuildVersionsRequest
  property_count: 3
  slug: amazon-ec2-image-builder-list-component-build-versions-request
- name: ListComponentBuildVersionsResponse
  property_count: 3
  slug: amazon-ec2-image-builder-list-component-build-versions-response
- name: ListComponentsRequest
  property_count: 5
  slug: amazon-ec2-image-builder-list-components-request
- name: ListComponentsResponse
  property_count: 3
  slug: amazon-ec2-image-builder-list-components-response
- name: ListContainerRecipesRequest
  property_count: 4
  slug: amazon-ec2-image-builder-list-container-recipes-request
- name: ListContainerRecipesResponse
  property_count: 3
  slug: amazon-ec2-image-builder-list-container-recipes-response
- name: ListDistributionConfigurationsRequest
  property_count: 3
  slug: amazon-ec2-image-builder-list-distribution-configurations-request
- name: ListDistributionConfigurationsResponse
  property_count: 3
  slug: amazon-ec2-image-builder-list-distribution-configurations-response
- name: ListImageBuildVersionsRequest
  property_count: 4
  slug: amazon-ec2-image-builder-list-image-build-versions-request
- name: ListImageBuildVersionsResponse
  property_count: 3
  slug: amazon-ec2-image-builder-list-image-build-versions-response
- name: ListImagePackagesRequest
  property_count: 3
  slug: amazon-ec2-image-builder-list-image-packages-request
- name: ListImagePackagesResponse
  property_count: 3
  slug: amazon-ec2-image-builder-list-image-packages-response
- name: ListImagePipelineImagesRequest
  property_count: 4
  slug: amazon-ec2-image-builder-list-image-pipeline-images-request
- name: ListImagePipelineImagesResponse
  property_count: 3
  slug: amazon-ec2-image-builder-list-image-pipeline-images-response
- name: ListImageRecipesRequest
  property_count: 4
  slug: amazon-ec2-image-builder-list-image-recipes-request
- name: ListImageRecipesResponse
  property_count: 3
  slug: amazon-ec2-image-builder-list-image-recipes-response
- name: ListImageScanFindingsRequest
  property_count: 3
  slug: amazon-ec2-image-builder-list-image-scan-findings-request
- name: ListImageScanFindingsResponse
  property_count: 3
  slug: amazon-ec2-image-builder-list-image-scan-findings-response
- name: ListImagesRequest
  property_count: 6
  slug: amazon-ec2-image-builder-list-images-request
- name: ListImagesResponse
  property_count: 3
  slug: amazon-ec2-image-builder-list-images-response
- name: ListInfrastructureConfigurationsRequest
  property_count: 3
  slug: amazon-ec2-image-builder-list-infrastructure-configurations-request
- name: ListInfrastructureConfigurationsResponse
  property_count: 3
  slug: amazon-ec2-image-builder-list-infrastructure-configurations-response
- name: ListTagsForResourceRequest
  property_count: 1
  slug: amazon-ec2-image-builder-list-tags-for-resource-request
- name: ListTagsForResourceResponse
  property_count: 1
  slug: amazon-ec2-image-builder-list-tags-for-resource-response
- name: ListWorkflowExecutionsRequest
  property_count: 3
  slug: amazon-ec2-image-builder-list-workflow-executions-request
- name: ListWorkflowExecutionsResponse
  property_count: 5
  slug: amazon-ec2-image-builder-list-workflow-executions-response
- name: ListWorkflowStepExecutionsRequest
  property_count: 3
  slug: amazon-ec2-image-builder-list-workflow-step-executions-request
- name: ListWorkflowStepExecutionsResponse
  property_count: 7
  slug: amazon-ec2-image-builder-list-workflow-step-executions-response
- name: PutComponentPolicyRequest
  property_count: 2
  slug: amazon-ec2-image-builder-put-component-policy-request
- name: PutComponentPolicyResponse
  property_count: 2
  slug: amazon-ec2-image-builder-put-component-policy-response
- name: PutContainerRecipePolicyRequest
  property_count: 2
  slug: amazon-ec2-image-builder-put-container-recipe-policy-request
- name: PutContainerRecipePolicyResponse
  property_count: 2
  slug: amazon-ec2-image-builder-put-container-recipe-policy-response
- name: PutImagePolicyRequest
  property_count: 2
  slug: amazon-ec2-image-builder-put-image-policy-request
- name: PutImagePolicyResponse
  property_count: 2
  slug: amazon-ec2-image-builder-put-image-policy-response
- name: PutImageRecipePolicyRequest
  property_count: 2
  slug: amazon-ec2-image-builder-put-image-recipe-policy-request
- name: PutImageRecipePolicyResponse
  property_count: 2
  slug: amazon-ec2-image-builder-put-image-recipe-policy-response
- name: StartImagePipelineExecutionRequest
  property_count: 3
  slug: amazon-ec2-image-builder-start-image-pipeline-execution-request
- name: StartImagePipelineExecutionResponse
  property_count: 3
  slug: amazon-ec2-image-builder-start-image-pipeline-execution-response
- name: StartResourceStateUpdateRequest
  property_count: 7
  slug: amazon-ec2-image-builder-start-resource-state-update-request
- name: TagResourceRequest
  property_count: 2
  slug: amazon-ec2-image-builder-tag-resource-request
- name: TagResourceResponse
  property_count: 0
  slug: amazon-ec2-image-builder-tag-resource-response
- name: UntagResourceRequest
  property_count: 2
  slug: amazon-ec2-image-builder-untag-resource-request
- name: UntagResourceResponse
  property_count: 0
  slug: amazon-ec2-image-builder-untag-resource-response
- name: UpdateDistributionConfigurationRequest
  property_count: 4
  slug: amazon-ec2-image-builder-update-distribution-configuration-request
- name: UpdateDistributionConfigurationResponse
  property_count: 3
  slug: amazon-ec2-image-builder-update-distribution-configuration-response
- name: UpdateImagePipelineRequest
  property_count: 16
  slug: amazon-ec2-image-builder-update-image-pipeline-request
- name: UpdateImagePipelineResponse
  property_count: 3
  slug: amazon-ec2-image-builder-update-image-pipeline-response
- name: UpdateInfrastructureConfigurationRequest
  property_count: 16
  slug: amazon-ec2-image-builder-update-infrastructure-configuration-request
- name: UpdateInfrastructureConfigurationResponse
  property_count: 3
  slug: amazon-ec2-image-builder-update-infrastructure-configuration-response
- name: UpdateLifecyclePolicyRequest
  property_count: 8
  slug: amazon-ec2-image-builder-update-lifecycle-policy-request
- name: AccountAggregation
  property_count: 2
  slug: ec2-image-builder-account-aggregation
- name: AccountId
  property_count: 0
  slug: ec2-image-builder-account-id
- name: AccountList
  property_count: 0
  slug: ec2-image-builder-account-list
- name: AdditionalInstanceConfiguration
  property_count: 2
  slug: ec2-image-builder-additional-instance-configuration
- name: AmiDistributionConfiguration
  property_count: 6
  slug: ec2-image-builder-ami-distribution-configuration
- name: AmiList
  property_count: 0
  slug: ec2-image-builder-ami-list
- name: AmiNameString
  property_count: 0
  slug: ec2-image-builder-ami-name-string
- name: Ami
  property_count: 6
  slug: ec2-image-builder-ami
- name: Arn
  property_count: 0
  slug: ec2-image-builder-arn
- name: Boolean
  property_count: 0
  slug: ec2-image-builder-boolean
- name: BuildType
  property_count: 0
  slug: ec2-image-builder-build-type
- name: CallRateLimitExceededException
  property_count: 0
  slug: ec2-image-builder-call-rate-limit-exceeded-exception
- name: CancelImageCreationRequest
  property_count: 2
  slug: ec2-image-builder-cancel-image-creation-request
- name: CancelImageCreationResponse
  property_count: 3
  slug: ec2-image-builder-cancel-image-creation-response
- name: ClientException
  property_count: 0
  slug: ec2-image-builder-client-exception
- name: ClientToken
  property_count: 0
  slug: ec2-image-builder-client-token
- name: ComponentBuildVersionArn
  property_count: 0
  slug: ec2-image-builder-component-build-version-arn
- name: ComponentConfigurationList
  property_count: 0
  slug: ec2-image-builder-component-configuration-list
- name: ComponentConfiguration
  property_count: 2
  slug: ec2-image-builder-component-configuration
- name: ComponentData
  property_count: 0
  slug: ec2-image-builder-component-data
- name: ComponentFormat
  property_count: 0
  slug: ec2-image-builder-component-format
- name: ComponentParameterDescription
  property_count: 0
  slug: ec2-image-builder-component-parameter-description
- name: ComponentParameterDetailList
  property_count: 0
  slug: ec2-image-builder-component-parameter-detail-list
- name: ComponentParameterDetail
  property_count: 4
  slug: ec2-image-builder-component-parameter-detail
- name: ComponentParameterList
  property_count: 0
  slug: ec2-image-builder-component-parameter-list
- name: ComponentParameterName
  property_count: 0
  slug: ec2-image-builder-component-parameter-name
- name: ComponentParameter
  property_count: 2
  slug: ec2-image-builder-component-parameter
- name: ComponentParameterType
  property_count: 0
  slug: ec2-image-builder-component-parameter-type
- name: ComponentParameterValueList
  property_count: 0
  slug: ec2-image-builder-component-parameter-value-list
- name: ComponentParameterValue
  property_count: 0
  slug: ec2-image-builder-component-parameter-value
- name: Component
  property_count: 18
  slug: ec2-image-builder-component
- name: ComponentState
  property_count: 2
  slug: ec2-image-builder-component-state
- name: ComponentStatus
  property_count: 0
  slug: ec2-image-builder-component-status
- name: ComponentSummaryList
  property_count: 0
  slug: ec2-image-builder-component-summary-list
- name: ComponentSummary
  property_count: 14
  slug: ec2-image-builder-component-summary
- name: ComponentType
  property_count: 0
  slug: ec2-image-builder-component-type
- name: ComponentVersionArnOrBuildVersionArn
  property_count: 0
  slug: ec2-image-builder-component-version-arn-or-build-version-arn
- name: ComponentVersionArn
  property_count: 0
  slug: ec2-image-builder-component-version-arn
- name: ComponentVersionList
  property_count: 0
  slug: ec2-image-builder-component-version-list
- name: ComponentVersion
  property_count: 9
  slug: ec2-image-builder-component-version
- name: ContainerDistributionConfiguration
  property_count: 3
  slug: ec2-image-builder-container-distribution-configuration
- name: ContainerList
  property_count: 0
  slug: ec2-image-builder-container-list
- name: ContainerRecipeArn
  property_count: 0
  slug: ec2-image-builder-container-recipe-arn
- name: ContainerRecipe
  property_count: 17
  slug: ec2-image-builder-container-recipe
- name: ContainerRecipeSummaryList
  property_count: 0
  slug: ec2-image-builder-container-recipe-summary-list
- name: ContainerRecipeSummary
  property_count: 8
  slug: ec2-image-builder-container-recipe-summary
- name: ContainerRepositoryService
  property_count: 0
  slug: ec2-image-builder-container-repository-service
- name: Container
  property_count: 2
  slug: ec2-image-builder-container
- name: ContainerType
  property_count: 0
  slug: ec2-image-builder-container-type
- name: CreateComponentRequest
  property_count: 11
  slug: ec2-image-builder-create-component-request
- name: CreateComponentResponse
  property_count: 3
  slug: ec2-image-builder-create-component-response
- name: CreateContainerRecipeRequest
  property_count: 16
  slug: ec2-image-builder-create-container-recipe-request
- name: CreateContainerRecipeResponse
  property_count: 3
  slug: ec2-image-builder-create-container-recipe-response
- name: CreateDistributionConfigurationRequest
  property_count: 5
  slug: ec2-image-builder-create-distribution-configuration-request
- name: CreateDistributionConfigurationResponse
  property_count: 3
  slug: ec2-image-builder-create-distribution-configuration-response
- name: CreateImagePipelineRequest
  property_count: 13
  slug: ec2-image-builder-create-image-pipeline-request
- name: CreateImagePipelineResponse
  property_count: 3
  slug: ec2-image-builder-create-image-pipeline-response
- name: CreateImageRecipeRequest
  property_count: 10
  slug: ec2-image-builder-create-image-recipe-request
- name: CreateImageRecipeResponse
  property_count: 3
  slug: ec2-image-builder-create-image-recipe-response
- name: CreateImageRequest
  property_count: 9
  slug: ec2-image-builder-create-image-request
- name: CreateImageResponse
  property_count: 3
  slug: ec2-image-builder-create-image-response
- name: CreateInfrastructureConfigurationRequest
  property_count: 14
  slug: ec2-image-builder-create-infrastructure-configuration-request
- name: CreateInfrastructureConfigurationResponse
  property_count: 3
  slug: ec2-image-builder-create-infrastructure-configuration-response
- name: CvssScoreAdjustmentList
  property_count: 0
  slug: ec2-image-builder-cvss-score-adjustment-list
- name: CvssScoreAdjustment
  property_count: 2
  slug: ec2-image-builder-cvss-score-adjustment
- name: CvssScoreDetails
  property_count: 6
  slug: ec2-image-builder-cvss-score-details
- name: CvssScoreList
  property_count: 0
  slug: ec2-image-builder-cvss-score-list
- name: CvssScore
  property_count: 4
  slug: ec2-image-builder-cvss-score
- name: DateTime
  property_count: 0
  slug: ec2-image-builder-date-time
- name: DateTimeTimestamp
  property_count: 0
  slug: ec2-image-builder-date-time-timestamp
- name: DeleteComponentRequest
  property_count: 0
  slug: ec2-image-builder-delete-component-request
- name: DeleteComponentResponse
  property_count: 2
  slug: ec2-image-builder-delete-component-response
- name: DeleteContainerRecipeRequest
  property_count: 0
  slug: ec2-image-builder-delete-container-recipe-request
- name: DeleteContainerRecipeResponse
  property_count: 2
  slug: ec2-image-builder-delete-container-recipe-response
- name: DeleteDistributionConfigurationRequest
  property_count: 0
  slug: ec2-image-builder-delete-distribution-configuration-request
- name: DeleteDistributionConfigurationResponse
  property_count: 2
  slug: ec2-image-builder-delete-distribution-configuration-response
- name: DeleteImagePipelineRequest
  property_count: 0
  slug: ec2-image-builder-delete-image-pipeline-request
- name: DeleteImagePipelineResponse
  property_count: 2
  slug: ec2-image-builder-delete-image-pipeline-response
- name: DeleteImageRecipeRequest
  property_count: 0
  slug: ec2-image-builder-delete-image-recipe-request
- name: DeleteImageRecipeResponse
  property_count: 2
  slug: ec2-image-builder-delete-image-recipe-response
- name: DeleteImageRequest
  property_count: 0
  slug: ec2-image-builder-delete-image-request
- name: DeleteImageResponse
  property_count: 2
  slug: ec2-image-builder-delete-image-response
- name: DeleteInfrastructureConfigurationRequest
  property_count: 0
  slug: ec2-image-builder-delete-infrastructure-configuration-request
- name: DeleteInfrastructureConfigurationResponse
  property_count: 2
  slug: ec2-image-builder-delete-infrastructure-configuration-response
- name: DiskImageFormat
  property_count: 0
  slug: ec2-image-builder-disk-image-format
- name: DistributionConfigurationArn
  property_count: 0
  slug: ec2-image-builder-distribution-configuration-arn
- name: DistributionConfiguration
  property_count: 8
  slug: ec2-image-builder-distribution-configuration
- name: DistributionConfigurationSummaryList
  property_count: 0
  slug: ec2-image-builder-distribution-configuration-summary-list
- name: DistributionConfigurationSummary
  property_count: 7
  slug: ec2-image-builder-distribution-configuration-summary
- name: DistributionList
  property_count: 0
  slug: ec2-image-builder-distribution-list
- name: Distribution
  property_count: 7
  slug: ec2-image-builder-distribution
- name: DistributionTimeoutMinutes
  property_count: 0
  slug: ec2-image-builder-distribution-timeout-minutes
- name: DockerFileTemplate
  property_count: 0
  slug: ec2-image-builder-docker-file-template
- name: EbsInstanceBlockDeviceSpecification
  property_count: 8
  slug: ec2-image-builder-ebs-instance-block-device-specification
- name: EbsIopsInteger
  property_count: 0
  slug: ec2-image-builder-ebs-iops-integer
- name: EbsVolumeSizeInteger
  property_count: 0
  slug: ec2-image-builder-ebs-volume-size-integer
- name: EbsVolumeThroughput
  property_count: 0
  slug: ec2-image-builder-ebs-volume-throughput
- name: EbsVolumeType
  property_count: 0
  slug: ec2-image-builder-ebs-volume-type
- name: EcrConfiguration
  property_count: 2
  slug: ec2-image-builder-ecr-configuration
- name: EmptyString
  property_count: 0
  slug: ec2-image-builder-empty-string
- name: FastLaunchConfigurationList
  property_count: 0
  slug: ec2-image-builder-fast-launch-configuration-list
- name: FastLaunchConfiguration
  property_count: 5
  slug: ec2-image-builder-fast-launch-configuration
- name: FastLaunchLaunchTemplateSpecification
  property_count: 3
  slug: ec2-image-builder-fast-launch-launch-template-specification
- name: FastLaunchSnapshotConfiguration
  property_count: 1
  slug: ec2-image-builder-fast-launch-snapshot-configuration
- name: FilterList
  property_count: 0
  slug: ec2-image-builder-filter-list
- name: FilterName
  property_count: 0
  slug: ec2-image-builder-filter-name
- name: Filter
  property_count: 2
  slug: ec2-image-builder-filter
- name: FilterValue
  property_count: 0
  slug: ec2-image-builder-filter-value
- name: FilterValues
  property_count: 0
  slug: ec2-image-builder-filter-values
- name: ForbiddenException
  property_count: 0
  slug: ec2-image-builder-forbidden-exception
- name: GetComponentPolicyRequest
  property_count: 0
  slug: ec2-image-builder-get-component-policy-request
- name: GetComponentPolicyResponse
  property_count: 2
  slug: ec2-image-builder-get-component-policy-response
- name: GetComponentRequest
  property_count: 0
  slug: ec2-image-builder-get-component-request
- name: GetComponentResponse
  property_count: 2
  slug: ec2-image-builder-get-component-response
- name: GetContainerRecipePolicyRequest
  property_count: 0
  slug: ec2-image-builder-get-container-recipe-policy-request
- name: GetContainerRecipePolicyResponse
  property_count: 2
  slug: ec2-image-builder-get-container-recipe-policy-response
- name: GetContainerRecipeRequest
  property_count: 0
  slug: ec2-image-builder-get-container-recipe-request
- name: GetContainerRecipeResponse
  property_count: 2
  slug: ec2-image-builder-get-container-recipe-response
- name: GetDistributionConfigurationRequest
  property_count: 0
  slug: ec2-image-builder-get-distribution-configuration-request
- name: GetDistributionConfigurationResponse
  property_count: 2
  slug: ec2-image-builder-get-distribution-configuration-response
- name: GetImagePipelineRequest
  property_count: 0
  slug: ec2-image-builder-get-image-pipeline-request
- name: GetImagePipelineResponse
  property_count: 2
  slug: ec2-image-builder-get-image-pipeline-response
- name: GetImagePolicyRequest
  property_count: 0
  slug: ec2-image-builder-get-image-policy-request
- name: GetImagePolicyResponse
  property_count: 2
  slug: ec2-image-builder-get-image-policy-response
- name: GetImageRecipePolicyRequest
  property_count: 0
  slug: ec2-image-builder-get-image-recipe-policy-request
- name: GetImageRecipePolicyResponse
  property_count: 2
  slug: ec2-image-builder-get-image-recipe-policy-response
- name: GetImageRecipeRequest
  property_count: 0
  slug: ec2-image-builder-get-image-recipe-request
- name: GetImageRecipeResponse
  property_count: 2
  slug: ec2-image-builder-get-image-recipe-response
- name: GetImageRequest
  property_count: 0
  slug: ec2-image-builder-get-image-request
- name: GetImageResponse
  property_count: 2
  slug: ec2-image-builder-get-image-response
- name: GetInfrastructureConfigurationRequest
  property_count: 0
  slug: ec2-image-builder-get-infrastructure-configuration-request
- name: GetInfrastructureConfigurationResponse
  property_count: 2
  slug: ec2-image-builder-get-infrastructure-configuration-response
- name: GetWorkflowExecutionRequest
  property_count: 0
  slug: ec2-image-builder-get-workflow-execution-request
- name: GetWorkflowExecutionResponse
  property_count: 13
  slug: ec2-image-builder-get-workflow-execution-response
- name: GetWorkflowStepExecutionRequest
  property_count: 0
  slug: ec2-image-builder-get-workflow-step-execution-request
- name: GetWorkflowStepExecutionResponse
  property_count: 17
  slug: ec2-image-builder-get-workflow-step-execution-response
- name: HttpPutResponseHopLimit
  property_count: 0
  slug: ec2-image-builder-http-put-response-hop-limit
- name: HttpTokens
  property_count: 0
  slug: ec2-image-builder-http-tokens
- name: IdempotentParameterMismatchException
  property_count: 0
  slug: ec2-image-builder-idempotent-parameter-mismatch-exception
- name: ImageAggregation
  property_count: 2
  slug: ec2-image-builder-image-aggregation
- name: ImageBuildMessage
  property_count: 0
  slug: ec2-image-builder-image-build-message
- name: ImageBuildVersionArn
  property_count: 0
  slug: ec2-image-builder-image-build-version-arn
- name: ImageBuilderArn
  property_count: 0
  slug: ec2-image-builder-image-builder-arn
- name: ImagePackageList
  property_count: 0
  slug: ec2-image-builder-image-package-list
- name: ImagePackage
  property_count: 2
  slug: ec2-image-builder-image-package
- name: ImagePipelineAggregation
  property_count: 2
  slug: ec2-image-builder-image-pipeline-aggregation
- name: ImagePipelineArn
  property_count: 0
  slug: ec2-image-builder-image-pipeline-arn
- name: ImagePipelineList
  property_count: 0
  slug: ec2-image-builder-image-pipeline-list
- name: ImagePipeline
  property_count: 18
  slug: ec2-image-builder-image-pipeline
- name: ImageRecipeArn
  property_count: 0
  slug: ec2-image-builder-image-recipe-arn
- name: ImageRecipe
  property_count: 14
  slug: ec2-image-builder-image-recipe
- name: ImageRecipeSummaryList
  property_count: 0
  slug: ec2-image-builder-image-recipe-summary-list
- name: ImageRecipeSummary
  property_count: 7
  slug: ec2-image-builder-image-recipe-summary
- name: ImageScanFindingAggregation
  property_count: 4
  slug: ec2-image-builder-image-scan-finding-aggregation
- name: ImageScanFindingAggregationsList
  property_count: 0
  slug: ec2-image-builder-image-scan-finding-aggregations-list
- name: ImageScanFinding
  property_count: 14
  slug: ec2-image-builder-image-scan-finding
- name: ImageScanFindingsFilterList
  property_count: 0
  slug: ec2-image-builder-image-scan-findings-filter-list
- name: ImageScanFindingsFilter
  property_count: 2
  slug: ec2-image-builder-image-scan-findings-filter
- name: ImageScanFindingsFilterValues
  property_count: 0
  slug: ec2-image-builder-image-scan-findings-filter-values
- name: ImageScanFindingsList
  property_count: 0
  slug: ec2-image-builder-image-scan-findings-list
- name: ImageScanState
  property_count: 2
  slug: ec2-image-builder-image-scan-state
- name: ImageScanStatus
  property_count: 0
  slug: ec2-image-builder-image-scan-status
- name: ImageScanningConfiguration
  property_count: 2
  slug: ec2-image-builder-image-scanning-configuration
- name: Image
  property_count: 22
  slug: ec2-image-builder-image
- name: ImageSource
  property_count: 0
  slug: ec2-image-builder-image-source
- name: ImageState
  property_count: 2
  slug: ec2-image-builder-image-state
- name: ImageStatus
  property_count: 0
  slug: ec2-image-builder-image-status
- name: ImageSummaryList
  property_count: 0
  slug: ec2-image-builder-image-summary-list
- name: ImageSummary
  property_count: 13
  slug: ec2-image-builder-image-summary
- name: ImageTestsConfiguration
  property_count: 2
  slug: ec2-image-builder-image-tests-configuration
- name: ImageTestsTimeoutMinutes
  property_count: 0
  slug: ec2-image-builder-image-tests-timeout-minutes
- name: ImageType
  property_count: 0
  slug: ec2-image-builder-image-type
- name: ImageVersionArnOrBuildVersionArn
  property_count: 0
  slug: ec2-image-builder-image-version-arn-or-build-version-arn
- name: ImageVersionArn
  property_count: 0
  slug: ec2-image-builder-image-version-arn
- name: ImageVersionList
  property_count: 0
  slug: ec2-image-builder-image-version-list
- name: ImageVersion
  property_count: 10
  slug: ec2-image-builder-image-version
- name: ImportComponentRequest
  property_count: 12
  slug: ec2-image-builder-import-component-request
- name: ImportComponentResponse
  property_count: 3
  slug: ec2-image-builder-import-component-response
- name: ImportVmImageRequest
  property_count: 8
  slug: ec2-image-builder-import-vm-image-request
- name: ImportVmImageResponse
  property_count: 3
  slug: ec2-image-builder-import-vm-image-response
- name: InfrastructureConfigurationArn
  property_count: 0
  slug: ec2-image-builder-infrastructure-configuration-arn
- name: InfrastructureConfiguration
  property_count: 16
  slug: ec2-image-builder-infrastructure-configuration
- name: InfrastructureConfigurationSummaryList
  property_count: 0
  slug: ec2-image-builder-infrastructure-configuration-summary-list
- name: InfrastructureConfigurationSummary
  property_count: 9
  slug: ec2-image-builder-infrastructure-configuration-summary
- name: InlineComponentData
  property_count: 0
  slug: ec2-image-builder-inline-component-data
- name: InlineDockerFileTemplate
  property_count: 0
  slug: ec2-image-builder-inline-docker-file-template
- name: InspectorScoreDetails
  property_count: 1
  slug: ec2-image-builder-inspector-score-details
- name: InstanceBlockDeviceMapping
  property_count: 4
  slug: ec2-image-builder-instance-block-device-mapping
- name: InstanceBlockDeviceMappings
  property_count: 0
  slug: ec2-image-builder-instance-block-device-mappings
- name: InstanceConfiguration
  property_count: 2
  slug: ec2-image-builder-instance-configuration
- name: InstanceMetadataOptions
  property_count: 2
  slug: ec2-image-builder-instance-metadata-options
- name: InstanceProfileNameType
  property_count: 0
  slug: ec2-image-builder-instance-profile-name-type
- name: InstanceTypeList
  property_count: 0
  slug: ec2-image-builder-instance-type-list
- name: InstanceType
  property_count: 0
  slug: ec2-image-builder-instance-type
- name: InvalidPaginationTokenException
  property_count: 0
  slug: ec2-image-builder-invalid-pagination-token-exception
- name: InvalidParameterCombinationException
  property_count: 0
  slug: ec2-image-builder-invalid-parameter-combination-exception
- name: InvalidParameterException
  property_count: 0
  slug: ec2-image-builder-invalid-parameter-exception
- name: InvalidParameterValueException
  property_count: 0
  slug: ec2-image-builder-invalid-parameter-value-exception
- name: InvalidRequestException
  property_count: 0
  slug: ec2-image-builder-invalid-request-exception
- name: InvalidVersionNumberException
  property_count: 0
  slug: ec2-image-builder-invalid-version-number-exception
- name: LaunchPermissionConfiguration
  property_count: 4
  slug: ec2-image-builder-launch-permission-configuration
- name: LaunchTemplateConfigurationList
  property_count: 0
  slug: ec2-image-builder-launch-template-configuration-list
- name: LaunchTemplateConfiguration
  property_count: 3
  slug: ec2-image-builder-launch-template-configuration
- name: LaunchTemplateId
  property_count: 0
  slug: ec2-image-builder-launch-template-id
- name: LicenseConfigurationArnList
  property_count: 0
  slug: ec2-image-builder-license-configuration-arn-list
- name: LicenseConfigurationArn
  property_count: 0
  slug: ec2-image-builder-license-configuration-arn
- name: ListComponentBuildVersionsRequest
  property_count: 3
  slug: ec2-image-builder-list-component-build-versions-request
- name: ListComponentBuildVersionsResponse
  property_count: 3
  slug: ec2-image-builder-list-component-build-versions-response
- name: ListComponentsRequest
  property_count: 5
  slug: ec2-image-builder-list-components-request
- name: ListComponentsResponse
  property_count: 3
  slug: ec2-image-builder-list-components-response
- name: ListContainerRecipesRequest
  property_count: 4
  slug: ec2-image-builder-list-container-recipes-request
- name: ListContainerRecipesResponse
  property_count: 3
  slug: ec2-image-builder-list-container-recipes-response
- name: ListDistributionConfigurationsRequest
  property_count: 3
  slug: ec2-image-builder-list-distribution-configurations-request
- name: ListDistributionConfigurationsResponse
  property_count: 3
  slug: ec2-image-builder-list-distribution-configurations-response
- name: ListImageBuildVersionsRequest
  property_count: 4
  slug: ec2-image-builder-list-image-build-versions-request
- name: ListImageBuildVersionsResponse
  property_count: 3
  slug: ec2-image-builder-list-image-build-versions-response
- name: ListImagePackagesRequest
  property_count: 3
  slug: ec2-image-builder-list-image-packages-request
- name: ListImagePackagesResponse
  property_count: 3
  slug: ec2-image-builder-list-image-packages-response
- name: ListImagePipelineImagesRequest
  property_count: 4
  slug: ec2-image-builder-list-image-pipeline-images-request
- name: ListImagePipelineImagesResponse
  property_count: 3
  slug: ec2-image-builder-list-image-pipeline-images-response
- name: ListImagePipelinesRequest
  property_count: 3
  slug: ec2-image-builder-list-image-pipelines-request
- name: ListImagePipelinesResponse
  property_count: 3
  slug: ec2-image-builder-list-image-pipelines-response
- name: ListImageRecipesRequest
  property_count: 4
  slug: ec2-image-builder-list-image-recipes-request
- name: ListImageRecipesResponse
  property_count: 3
  slug: ec2-image-builder-list-image-recipes-response
- name: ListImageScanFindingAggregationsRequest
  property_count: 2
  slug: ec2-image-builder-list-image-scan-finding-aggregations-request
- name: ListImageScanFindingAggregationsResponse
  property_count: 4
  slug: ec2-image-builder-list-image-scan-finding-aggregations-response
- name: ListImageScanFindingsRequest
  property_count: 3
  slug: ec2-image-builder-list-image-scan-findings-request
- name: ListImageScanFindingsResponse
  property_count: 3
  slug: ec2-image-builder-list-image-scan-findings-response
- name: ListImagesRequest
  property_count: 6
  slug: ec2-image-builder-list-images-request
- name: ListImagesResponse
  property_count: 3
  slug: ec2-image-builder-list-images-response
- name: ListInfrastructureConfigurationsRequest
  property_count: 3
  slug: ec2-image-builder-list-infrastructure-configurations-request
- name: ListInfrastructureConfigurationsResponse
  property_count: 3
  slug: ec2-image-builder-list-infrastructure-configurations-response
- name: ListTagsForResourceRequest
  property_count: 0
  slug: ec2-image-builder-list-tags-for-resource-request
- name: ListTagsForResourceResponse
  property_count: 1
  slug: ec2-image-builder-list-tags-for-resource-response
- name: ListWorkflowExecutionsRequest
  property_count: 3
  slug: ec2-image-builder-list-workflow-executions-request
- name: ListWorkflowExecutionsResponse
  property_count: 5
  slug: ec2-image-builder-list-workflow-executions-response
- name: ListWorkflowStepExecutionsRequest
  property_count: 3
  slug: ec2-image-builder-list-workflow-step-executions-request
- name: ListWorkflowStepExecutionsResponse
  property_count: 7
  slug: ec2-image-builder-list-workflow-step-executions-response
- name: Logging
  property_count: 1
  slug: ec2-image-builder-logging
- name: MaxParallelLaunches
  property_count: 0
  slug: ec2-image-builder-max-parallel-launches
- name: NonEmptyStringList
  property_count: 0
  slug: ec2-image-builder-non-empty-string-list
- name: NonEmptyString
  property_count: 0
  slug: ec2-image-builder-non-empty-string
- name: NonNegativeDouble
  property_count: 0
  slug: ec2-image-builder-non-negative-double
- name: NullableBoolean
  property_count: 0
  slug: ec2-image-builder-nullable-boolean
- name: OrganizationArnList
  property_count: 0
  slug: ec2-image-builder-organization-arn-list
- name: OrganizationArn
  property_count: 0
  slug: ec2-image-builder-organization-arn
- name: OrganizationalUnitArnList
  property_count: 0
  slug: ec2-image-builder-organizational-unit-arn-list
- name: OrganizationalUnitArn
  property_count: 0
  slug: ec2-image-builder-organizational-unit-arn
- name: OsVersionList
  property_count: 0
  slug: ec2-image-builder-os-version-list
- name: OsVersion
  property_count: 0
  slug: ec2-image-builder-os-version
- name: OutputResources
  property_count: 2
  slug: ec2-image-builder-output-resources
- name: Ownership
  property_count: 0
  slug: ec2-image-builder-ownership
- name: PackageArchitecture
  property_count: 0
  slug: ec2-image-builder-package-architecture
- name: PackageEpoch
  property_count: 0
  slug: ec2-image-builder-package-epoch
- name: PackageVulnerabilityDetails
  property_count: 10
  slug: ec2-image-builder-package-vulnerability-details
- name: PaginationToken
  property_count: 0
  slug: ec2-image-builder-pagination-token
- name: PipelineExecutionStartCondition
  property_count: 0
  slug: ec2-image-builder-pipeline-execution-start-condition
- name: PipelineStatus
  property_count: 0
  slug: ec2-image-builder-pipeline-status
- name: Platform
  property_count: 0
  slug: ec2-image-builder-platform
- name: PutComponentPolicyRequest
  property_count: 2
  slug: ec2-image-builder-put-component-policy-request
- name: PutComponentPolicyResponse
  property_count: 2
  slug: ec2-image-builder-put-component-policy-response
- name: PutContainerRecipePolicyRequest
  property_count: 2
  slug: ec2-image-builder-put-container-recipe-policy-request
- name: PutContainerRecipePolicyResponse
  property_count: 2
  slug: ec2-image-builder-put-container-recipe-policy-response
- name: PutImagePolicyRequest
  property_count: 2
  slug: ec2-image-builder-put-image-policy-request
- name: PutImagePolicyResponse
  property_count: 2
  slug: ec2-image-builder-put-image-policy-response
- name: PutImageRecipePolicyRequest
  property_count: 2
  slug: ec2-image-builder-put-image-recipe-policy-request
- name: PutImageRecipePolicyResponse
  property_count: 2
  slug: ec2-image-builder-put-image-recipe-policy-response
- name: RegionList
  property_count: 0
  slug: ec2-image-builder-region-list
- name: RemediationRecommendation
  property_count: 2
  slug: ec2-image-builder-remediation-recommendation
- name: Remediation
  property_count: 1
  slug: ec2-image-builder-remediation
- name: ResourceAlreadyExistsException
  property_count: 0
  slug: ec2-image-builder-resource-already-exists-exception
- name: ResourceDependencyException
  property_count: 0
  slug: ec2-image-builder-resource-dependency-exception
- name: ResourceInUseException
  property_count: 0
  slug: ec2-image-builder-resource-in-use-exception
- name: ResourceName
  property_count: 0
  slug: ec2-image-builder-resource-name
- name: ResourceNotFoundException
  property_count: 0
  slug: ec2-image-builder-resource-not-found-exception
- name: ResourcePolicyDocument
  property_count: 0
  slug: ec2-image-builder-resource-policy-document
- name: ResourceTagMap
  property_count: 0
  slug: ec2-image-builder-resource-tag-map
- name: RestrictedInteger
  property_count: 0
  slug: ec2-image-builder-restricted-integer
- name: S3ExportConfiguration
  property_count: 4
  slug: ec2-image-builder-s3-export-configuration
- name: S3Logs
  property_count: 2
  slug: ec2-image-builder-s3-logs
- name: Schedule
  property_count: 3
  slug: ec2-image-builder-schedule
- name: SecurityGroupIds
  property_count: 0
  slug: ec2-image-builder-security-group-ids
- name: ServiceException
  property_count: 0
  slug: ec2-image-builder-service-exception
- name: ServiceQuotaExceededException
  property_count: 0
  slug: ec2-image-builder-service-quota-exceeded-exception
- name: ServiceUnavailableException
  property_count: 0
  slug: ec2-image-builder-service-unavailable-exception
- name: SeverityCountNumber
  property_count: 0
  slug: ec2-image-builder-severity-count-number
- name: SeverityCounts
  property_count: 4
  slug: ec2-image-builder-severity-counts
- name: SnsTopicArn
  property_count: 0
  slug: ec2-image-builder-sns-topic-arn
- name: SourceLayerHash
  property_count: 0
  slug: ec2-image-builder-source-layer-hash
- name: StartImagePipelineExecutionRequest
  property_count: 2
  slug: ec2-image-builder-start-image-pipeline-execution-request
- name: StartImagePipelineExecutionResponse
  property_count: 3
  slug: ec2-image-builder-start-image-pipeline-execution-response
- name: StringList
  property_count: 0
  slug: ec2-image-builder-string-list
- name: SystemsManagerAgent
  property_count: 1
  slug: ec2-image-builder-systems-manager-agent
- name: TagKeyList
  property_count: 0
  slug: ec2-image-builder-tag-key-list
- name: TagKey
  property_count: 0
  slug: ec2-image-builder-tag-key
- name: TagMap
  property_count: 0
  slug: ec2-image-builder-tag-map
- name: TagResourceRequest
  property_count: 1
  slug: ec2-image-builder-tag-resource-request
- name: TagResourceResponse
  property_count: 0
  slug: ec2-image-builder-tag-resource-response
- name: TagValue
  property_count: 0
  slug: ec2-image-builder-tag-value
- name: TargetContainerRepository
  property_count: 2
  slug: ec2-image-builder-target-container-repository
- name: TargetResourceCount
  property_count: 0
  slug: ec2-image-builder-target-resource-count
- name: Timezone
  property_count: 0
  slug: ec2-image-builder-timezone
- name: UntagResourceRequest
  property_count: 0
  slug: ec2-image-builder-untag-resource-request
- name: UntagResourceResponse
  property_count: 0
  slug: ec2-image-builder-untag-resource-response
- name: UpdateDistributionConfigurationRequest
  property_count: 4
  slug: ec2-image-builder-update-distribution-configuration-request
- name: UpdateDistributionConfigurationResponse
  property_count: 3
  slug: ec2-image-builder-update-distribution-configuration-response
- name: UpdateImagePipelineRequest
  property_count: 12
  slug: ec2-image-builder-update-image-pipeline-request
- name: UpdateImagePipelineResponse
  property_count: 3
  slug: ec2-image-builder-update-image-pipeline-response
- name: UpdateInfrastructureConfigurationRequest
  property_count: 13
  slug: ec2-image-builder-update-infrastructure-configuration-request
- name: UpdateInfrastructureConfigurationResponse
  property_count: 3
  slug: ec2-image-builder-update-infrastructure-configuration-response
- name: Uri
  property_count: 0
  slug: ec2-image-builder-uri
- name: UserDataOverride
  property_count: 0
  slug: ec2-image-builder-user-data-override
- name: VersionNumber
  property_count: 0
  slug: ec2-image-builder-version-number
- name: VulnerabilityIdAggregation
  property_count: 2
  slug: ec2-image-builder-vulnerability-id-aggregation
- name: VulnerabilityIdList
  property_count: 0
  slug: ec2-image-builder-vulnerability-id-list
- name: VulnerabilityId
  property_count: 0
  slug: ec2-image-builder-vulnerability-id
- name: VulnerablePackageList
  property_count: 0
  slug: ec2-image-builder-vulnerable-package-list
- name: VulnerablePackage
  property_count: 10
  slug: ec2-image-builder-vulnerable-package
- name: WorkflowBuildVersionArn
  property_count: 0
  slug: ec2-image-builder-workflow-build-version-arn
- name: WorkflowExecutionId
  property_count: 0
  slug: ec2-image-builder-workflow-execution-id
- name: WorkflowExecutionMessage
  property_count: 0
  slug: ec2-image-builder-workflow-execution-message
- name: WorkflowExecutionMetadata
  property_count: 11
  slug: ec2-image-builder-workflow-execution-metadata
- name: WorkflowExecutionStatus
  property_count: 0
  slug: ec2-image-builder-workflow-execution-status
- name: WorkflowExecutionsList
  property_count: 0
  slug: ec2-image-builder-workflow-executions-list
- name: WorkflowStepAction
  property_count: 0
  slug: ec2-image-builder-workflow-step-action
- name: WorkflowStepCount
  property_count: 0
  slug: ec2-image-builder-workflow-step-count
- name: WorkflowStepDescription
  property_count: 0
  slug: ec2-image-builder-workflow-step-description
- name: WorkflowStepExecutionId
  property_count: 0
  slug: ec2-image-builder-workflow-step-execution-id
- name: WorkflowStepExecutionRollbackStatus
  property_count: 0
  slug: ec2-image-builder-workflow-step-execution-rollback-status
- name: WorkflowStepExecutionStatus
  property_count: 0
  slug: ec2-image-builder-workflow-step-execution-status
- name: WorkflowStepExecutionsList
  property_count: 0
  slug: ec2-image-builder-workflow-step-executions-list
- name: WorkflowStepInputs
  property_count: 0
  slug: ec2-image-builder-workflow-step-inputs
- name: WorkflowStepMessage
  property_count: 0
  slug: ec2-image-builder-workflow-step-message
- name: WorkflowStepMetadata
  property_count: 11
  slug: ec2-image-builder-workflow-step-metadata
- name: WorkflowStepName
  property_count: 0
  slug: ec2-image-builder-workflow-step-name
- name: WorkflowStepOutputs
  property_count: 0
  slug: ec2-image-builder-workflow-step-outputs
- name: WorkflowStepTimeoutSecondsInteger
  property_count: 0
  slug: ec2-image-builder-workflow-step-timeout-seconds-integer
- name: WorkflowType
  property_count: 0
  slug: ec2-image-builder-workflow-type
json_structures:
- name: Ec2 Image Builder Account Aggregation Structure
  property_count: 2
  slug: ec2-image-builder-account-aggregation-structure
- name: Ec2 Image Builder Account Id Structure
  property_count: 0
  slug: ec2-image-builder-account-id-structure
- name: Ec2 Image Builder Account List Structure
  property_count: 0
  slug: ec2-image-builder-account-list-structure
- name: Ec2 Image Builder Additional Instance Configuration Structure
  property_count: 2
  slug: ec2-image-builder-additional-instance-configuration-structure
- name: Ec2 Image Builder Ami Distribution Configuration Structure
  property_count: 6
  slug: ec2-image-builder-ami-distribution-configuration-structure
- name: Ec2 Image Builder Ami List Structure
  property_count: 0
  slug: ec2-image-builder-ami-list-structure
- name: Ec2 Image Builder Ami Name String Structure
  property_count: 0
  slug: ec2-image-builder-ami-name-string-structure
- name: Ec2 Image Builder Ami Structure
  property_count: 6
  slug: ec2-image-builder-ami-structure
- name: Ec2 Image Builder Arn Structure
  property_count: 0
  slug: ec2-image-builder-arn-structure
- name: Ec2 Image Builder Boolean Structure
  property_count: 0
  slug: ec2-image-builder-boolean-structure
- name: Ec2 Image Builder Build Type Structure
  property_count: 0
  slug: ec2-image-builder-build-type-structure
- name: Ec2 Image Builder Call Rate Limit Exceeded Exception Structure
  property_count: 0
  slug: ec2-image-builder-call-rate-limit-exceeded-exception-structure
- name: Ec2 Image Builder Cancel Image Creation Request Structure
  property_count: 2
  slug: ec2-image-builder-cancel-image-creation-request-structure
- name: Ec2 Image Builder Cancel Image Creation Response Structure
  property_count: 3
  slug: ec2-image-builder-cancel-image-creation-response-structure
- name: Ec2 Image Builder Client Exception Structure
  property_count: 0
  slug: ec2-image-builder-client-exception-structure
- name: Ec2 Image Builder Client Token Structure
  property_count: 0
  slug: ec2-image-builder-client-token-structure
- name: Ec2 Image Builder Component Build Version Arn Structure
  property_count: 0
  slug: ec2-image-builder-component-build-version-arn-structure
- name: Ec2 Image Builder Component Configuration List Structure
  property_count: 0
  slug: ec2-image-builder-component-configuration-list-structure
- name: Ec2 Image Builder Component Configuration Structure
  property_count: 2
  slug: ec2-image-builder-component-configuration-structure
- name: Ec2 Image Builder Component Data Structure
  property_count: 0
  slug: ec2-image-builder-component-data-structure
- name: Ec2 Image Builder Component Format Structure
  property_count: 0
  slug: ec2-image-builder-component-format-structure
- name: Ec2 Image Builder Component Parameter Description Structure
  property_count: 0
  slug: ec2-image-builder-component-parameter-description-structure
- name: Ec2 Image Builder Component Parameter Detail List Structure
  property_count: 0
  slug: ec2-image-builder-component-parameter-detail-list-structure
- name: Ec2 Image Builder Component Parameter Detail Structure
  property_count: 4
  slug: ec2-image-builder-component-parameter-detail-structure
- name: Ec2 Image Builder Component Parameter List Structure
  property_count: 0
  slug: ec2-image-builder-component-parameter-list-structure
- name: Ec2 Image Builder Component Parameter Name Structure
  property_count: 0
  slug: ec2-image-builder-component-parameter-name-structure
- name: Ec2 Image Builder Component Parameter Structure
  property_count: 2
  slug: ec2-image-builder-component-parameter-structure
- name: Ec2 Image Builder Component Parameter Type Structure
  property_count: 0
  slug: ec2-image-builder-component-parameter-type-structure
- name: Ec2 Image Builder Component Parameter Value List Structure
  property_count: 0
  slug: ec2-image-builder-component-parameter-value-list-structure
- name: Ec2 Image Builder Component Parameter Value Structure
  property_count: 0
  slug: ec2-image-builder-component-parameter-value-structure
- name: Ec2 Image Builder Component State Structure
  property_count: 2
  slug: ec2-image-builder-component-state-structure
- name: Ec2 Image Builder Component Status Structure
  property_count: 0
  slug: ec2-image-builder-component-status-structure
- name: Ec2 Image Builder Component Structure
  property_count: 18
  slug: ec2-image-builder-component-structure
- name: Ec2 Image Builder Component Summary List Structure
  property_count: 0
  slug: ec2-image-builder-component-summary-list-structure
- name: Ec2 Image Builder Component Summary Structure
  property_count: 14
  slug: ec2-image-builder-component-summary-structure
- name: Ec2 Image Builder Component Type Structure
  property_count: 0
  slug: ec2-image-builder-component-type-structure
- name: Ec2 Image Builder Component Version Arn Or Build Version Arn Structure
  property_count: 0
  slug: ec2-image-builder-component-version-arn-or-build-version-arn-structure
- name: Ec2 Image Builder Component Version Arn Structure
  property_count: 0
  slug: ec2-image-builder-component-version-arn-structure
- name: Ec2 Image Builder Component Version List Structure
  property_count: 0
  slug: ec2-image-builder-component-version-list-structure
- name: Ec2 Image Builder Component Version Structure
  property_count: 9
  slug: ec2-image-builder-component-version-structure
- name: Ec2 Image Builder Container Distribution Configuration Structure
  property_count: 3
  slug: ec2-image-builder-container-distribution-configuration-structure
- name: Ec2 Image Builder Container List Structure
  property_count: 0
  slug: ec2-image-builder-container-list-structure
- name: Ec2 Image Builder Container Recipe Arn Structure
  property_count: 0
  slug: ec2-image-builder-container-recipe-arn-structure
- name: Ec2 Image Builder Container Recipe Structure
  property_count: 17
  slug: ec2-image-builder-container-recipe-structure
- name: Ec2 Image Builder Container Recipe Summary List Structure
  property_count: 0
  slug: ec2-image-builder-container-recipe-summary-list-structure
- name: Ec2 Image Builder Container Recipe Summary Structure
  property_count: 8
  slug: ec2-image-builder-container-recipe-summary-structure
- name: Ec2 Image Builder Container Repository Service Structure
  property_count: 0
  slug: ec2-image-builder-container-repository-service-structure
- name: Ec2 Image Builder Container Structure
  property_count: 2
  slug: ec2-image-builder-container-structure
- name: Ec2 Image Builder Container Type Structure
  property_count: 0
  slug: ec2-image-builder-container-type-structure
- name: Ec2 Image Builder Create Component Request Structure
  property_count: 11
  slug: ec2-image-builder-create-component-request-structure
- name: Ec2 Image Builder Create Component Response Structure
  property_count: 3
  slug: ec2-image-builder-create-component-response-structure
- name: Ec2 Image Builder Create Container Recipe Request Structure
  property_count: 16
  slug: ec2-image-builder-create-container-recipe-request-structure
- name: Ec2 Image Builder Create Container Recipe Response Structure
  property_count: 3
  slug: ec2-image-builder-create-container-recipe-response-structure
- name: Ec2 Image Builder Create Distribution Configuration Request Structure
  property_count: 5
  slug: ec2-image-builder-create-distribution-configuration-request-structure
- name: Ec2 Image Builder Create Distribution Configuration Response Structure
  property_count: 3
  slug: ec2-image-builder-create-distribution-configuration-response-structure
- name: Ec2 Image Builder Create Image Pipeline Request Structure
  property_count: 13
  slug: ec2-image-builder-create-image-pipeline-request-structure
- name: Ec2 Image Builder Create Image Pipeline Response Structure
  property_count: 3
  slug: ec2-image-builder-create-image-pipeline-response-structure
- name: Ec2 Image Builder Create Image Recipe Request Structure
  property_count: 10
  slug: ec2-image-builder-create-image-recipe-request-structure
- name: Ec2 Image Builder Create Image Recipe Response Structure
  property_count: 3
  slug: ec2-image-builder-create-image-recipe-response-structure
- name: Ec2 Image Builder Create Image Request Structure
  property_count: 9
  slug: ec2-image-builder-create-image-request-structure
- name: Ec2 Image Builder Create Image Response Structure
  property_count: 3
  slug: ec2-image-builder-create-image-response-structure
- name: Ec2 Image Builder Create Infrastructure Configuration Request Structure
  property_count: 14
  slug: ec2-image-builder-create-infrastructure-configuration-request-structure
- name: Ec2 Image Builder Create Infrastructure Configuration Response Structure
  property_count: 3
  slug: ec2-image-builder-create-infrastructure-configuration-response-structure
- name: Ec2 Image Builder Cvss Score Adjustment List Structure
  property_count: 0
  slug: ec2-image-builder-cvss-score-adjustment-list-structure
- name: Ec2 Image Builder Cvss Score Adjustment Structure
  property_count: 2
  slug: ec2-image-builder-cvss-score-adjustment-structure
- name: Ec2 Image Builder Cvss Score Details Structure
  property_count: 6
  slug: ec2-image-builder-cvss-score-details-structure
- name: Ec2 Image Builder Cvss Score List Structure
  property_count: 0
  slug: ec2-image-builder-cvss-score-list-structure
- name: Ec2 Image Builder Cvss Score Structure
  property_count: 4
  slug: ec2-image-builder-cvss-score-structure
- name: Ec2 Image Builder Date Time Structure
  property_count: 0
  slug: ec2-image-builder-date-time-structure
- name: Ec2 Image Builder Date Time Timestamp Structure
  property_count: 0
  slug: ec2-image-builder-date-time-timestamp-structure
- name: Ec2 Image Builder Delete Component Request Structure
  property_count: 0
  slug: ec2-image-builder-delete-component-request-structure
- name: Ec2 Image Builder Delete Component Response Structure
  property_count: 2
  slug: ec2-image-builder-delete-component-response-structure
- name: Ec2 Image Builder Delete Container Recipe Request Structure
  property_count: 0
  slug: ec2-image-builder-delete-container-recipe-request-structure
- name: Ec2 Image Builder Delete Container Recipe Response Structure
  property_count: 2
  slug: ec2-image-builder-delete-container-recipe-response-structure
- name: Ec2 Image Builder Delete Distribution Configuration Request Structure
  property_count: 0
  slug: ec2-image-builder-delete-distribution-configuration-request-structure
- name: Ec2 Image Builder Delete Distribution Configuration Response Structure
  property_count: 2
  slug: ec2-image-builder-delete-distribution-configuration-response-structure
- name: Ec2 Image Builder Delete Image Pipeline Request Structure
  property_count: 0
  slug: ec2-image-builder-delete-image-pipeline-request-structure
- name: Ec2 Image Builder Delete Image Pipeline Response Structure
  property_count: 2
  slug: ec2-image-builder-delete-image-pipeline-response-structure
- name: Ec2 Image Builder Delete Image Recipe Request Structure
  property_count: 0
  slug: ec2-image-builder-delete-image-recipe-request-structure
- name: Ec2 Image Builder Delete Image Recipe Response Structure
  property_count: 2
  slug: ec2-image-builder-delete-image-recipe-response-structure
- name: Ec2 Image Builder Delete Image Request Structure
  property_count: 0
  slug: ec2-image-builder-delete-image-request-structure
- name: Ec2 Image Builder Delete Image Response Structure
  property_count: 2
  slug: ec2-image-builder-delete-image-response-structure
- name: Ec2 Image Builder Delete Infrastructure Configuration Request Structure
  property_count: 0
  slug: ec2-image-builder-delete-infrastructure-configuration-request-structure
- name: Ec2 Image Builder Delete Infrastructure Configuration Response Structure
  property_count: 2
  slug: ec2-image-builder-delete-infrastructure-configuration-response-structure
- name: Ec2 Image Builder Disk Image Format Structure
  property_count: 0
  slug: ec2-image-builder-disk-image-format-structure
- name: Ec2 Image Builder Distribution Configuration Arn Structure
  property_count: 0
  slug: ec2-image-builder-distribution-configuration-arn-structure
- name: Ec2 Image Builder Distribution Configuration Structure
  property_count: 8
  slug: ec2-image-builder-distribution-configuration-structure
- name: Ec2 Image Builder Distribution Configuration Summary List Structure
  property_count: 0
  slug: ec2-image-builder-distribution-configuration-summary-list-structure
- name: Ec2 Image Builder Distribution Configuration Summary Structure
  property_count: 7
  slug: ec2-image-builder-distribution-configuration-summary-structure
- name: Ec2 Image Builder Distribution List Structure
  property_count: 0
  slug: ec2-image-builder-distribution-list-structure
- name: Ec2 Image Builder Distribution Structure
  property_count: 7
  slug: ec2-image-builder-distribution-structure
- name: Ec2 Image Builder Distribution Timeout Minutes Structure
  property_count: 0
  slug: ec2-image-builder-distribution-timeout-minutes-structure
- name: Ec2 Image Builder Docker File Template Structure
  property_count: 0
  slug: ec2-image-builder-docker-file-template-structure
- name: Ec2 Image Builder Ebs Instance Block Device Specification Structure
  property_count: 8
  slug: ec2-image-builder-ebs-instance-block-device-specification-structure
- name: Ec2 Image Builder Ebs Iops Integer Structure
  property_count: 0
  slug: ec2-image-builder-ebs-iops-integer-structure
- name: Ec2 Image Builder Ebs Volume Size Integer Structure
  property_count: 0
  slug: ec2-image-builder-ebs-volume-size-integer-structure
- name: Ec2 Image Builder Ebs Volume Throughput Structure
  property_count: 0
  slug: ec2-image-builder-ebs-volume-throughput-structure
- name: Ec2 Image Builder Ebs Volume Type Structure
  property_count: 0
  slug: ec2-image-builder-ebs-volume-type-structure
- name: Ec2 Image Builder Ecr Configuration Structure
  property_count: 2
  slug: ec2-image-builder-ecr-configuration-structure
- name: Ec2 Image Builder Empty String Structure
  property_count: 0
  slug: ec2-image-builder-empty-string-structure
- name: Ec2 Image Builder Fast Launch Configuration List Structure
  property_count: 0
  slug: ec2-image-builder-fast-launch-configuration-list-structure
- name: Ec2 Image Builder Fast Launch Configuration Structure
  property_count: 5
  slug: ec2-image-builder-fast-launch-configuration-structure
- name: Ec2 Image Builder Fast Launch Launch Template Specification Structure
  property_count: 3
  slug: ec2-image-builder-fast-launch-launch-template-specification-structure
- name: Ec2 Image Builder Fast Launch Snapshot Configuration Structure
  property_count: 1
  slug: ec2-image-builder-fast-launch-snapshot-configuration-structure
- name: Ec2 Image Builder Filter List Structure
  property_count: 0
  slug: ec2-image-builder-filter-list-structure
- name: Ec2 Image Builder Filter Name Structure
  property_count: 0
  slug: ec2-image-builder-filter-name-structure
- name: Ec2 Image Builder Filter Structure
  property_count: 2
  slug: ec2-image-builder-filter-structure
- name: Ec2 Image Builder Filter Value Structure
  property_count: 0
  slug: ec2-image-builder-filter-value-structure
- name: Ec2 Image Builder Filter Values Structure
  property_count: 0
  slug: ec2-image-builder-filter-values-structure
- name: Ec2 Image Builder Forbidden Exception Structure
  property_count: 0
  slug: ec2-image-builder-forbidden-exception-structure
- name: Ec2 Image Builder Get Component Policy Request Structure
  property_count: 0
  slug: ec2-image-builder-get-component-policy-request-structure
- name: Ec2 Image Builder Get Component Policy Response Structure
  property_count: 2
  slug: ec2-image-builder-get-component-policy-response-structure
- name: Ec2 Image Builder Get Component Request Structure
  property_count: 0
  slug: ec2-image-builder-get-component-request-structure
- name: Ec2 Image Builder Get Component Response Structure
  property_count: 2
  slug: ec2-image-builder-get-component-response-structure
- name: Ec2 Image Builder Get Container Recipe Policy Request Structure
  property_count: 0
  slug: ec2-image-builder-get-container-recipe-policy-request-structure
- name: Ec2 Image Builder Get Container Recipe Policy Response Structure
  property_count: 2
  slug: ec2-image-builder-get-container-recipe-policy-response-structure
- name: Ec2 Image Builder Get Container Recipe Request Structure
  property_count: 0
  slug: ec2-image-builder-get-container-recipe-request-structure
- name: Ec2 Image Builder Get Container Recipe Response Structure
  property_count: 2
  slug: ec2-image-builder-get-container-recipe-response-structure
- name: Ec2 Image Builder Get Distribution Configuration Request Structure
  property_count: 0
  slug: ec2-image-builder-get-distribution-configuration-request-structure
- name: Ec2 Image Builder Get Distribution Configuration Response Structure
  property_count: 2
  slug: ec2-image-builder-get-distribution-configuration-response-structure
- name: Ec2 Image Builder Get Image Pipeline Request Structure
  property_count: 0
  slug: ec2-image-builder-get-image-pipeline-request-structure
- name: Ec2 Image Builder Get Image Pipeline Response Structure
  property_count: 2
  slug: ec2-image-builder-get-image-pipeline-response-structure
- name: Ec2 Image Builder Get Image Policy Request Structure
  property_count: 0
  slug: ec2-image-builder-get-image-policy-request-structure
- name: Ec2 Image Builder Get Image Policy Response Structure
  property_count: 2
  slug: ec2-image-builder-get-image-policy-response-structure
- name: Ec2 Image Builder Get Image Recipe Policy Request Structure
  property_count: 0
  slug: ec2-image-builder-get-image-recipe-policy-request-structure
- name: Ec2 Image Builder Get Image Recipe Policy Response Structure
  property_count: 2
  slug: ec2-image-builder-get-image-recipe-policy-response-structure
- name: Ec2 Image Builder Get Image Recipe Request Structure
  property_count: 0
  slug: ec2-image-builder-get-image-recipe-request-structure
- name: Ec2 Image Builder Get Image Recipe Response Structure
  property_count: 2
  slug: ec2-image-builder-get-image-recipe-response-structure
- name: Ec2 Image Builder Get Image Request Structure
  property_count: 0
  slug: ec2-image-builder-get-image-request-structure
- name: Ec2 Image Builder Get Image Response Structure
  property_count: 2
  slug: ec2-image-builder-get-image-response-structure
- name: Ec2 Image Builder Get Infrastructure Configuration Request Structure
  property_count: 0
  slug: ec2-image-builder-get-infrastructure-configuration-request-structure
- name: Ec2 Image Builder Get Infrastructure Configuration Response Structure
  property_count: 2
  slug: ec2-image-builder-get-infrastructure-configuration-response-structure
- name: Ec2 Image Builder Get Workflow Execution Request Structure
  property_count: 0
  slug: ec2-image-builder-get-workflow-execution-request-structure
- name: Ec2 Image Builder Get Workflow Execution Response Structure
  property_count: 13
  slug: ec2-image-builder-get-workflow-execution-response-structure
- name: Ec2 Image Builder Get Workflow Step Execution Request Structure
  property_count: 0
  slug: ec2-image-builder-get-workflow-step-execution-request-structure
- name: Ec2 Image Builder Get Workflow Step Execution Response Structure
  property_count: 17
  slug: ec2-image-builder-get-workflow-step-execution-response-structure
- name: Ec2 Image Builder Http Put Response Hop Limit Structure
  property_count: 0
  slug: ec2-image-builder-http-put-response-hop-limit-structure
- name: Ec2 Image Builder Http Tokens Structure
  property_count: 0
  slug: ec2-image-builder-http-tokens-structure
- name: Ec2 Image Builder Idempotent Parameter Mismatch Exception Structure
  property_count: 0
  slug: ec2-image-builder-idempotent-parameter-mismatch-exception-structure
- name: Ec2 Image Builder Image Aggregation Structure
  property_count: 2
  slug: ec2-image-builder-image-aggregation-structure
- name: Ec2 Image Builder Image Build Message Structure
  property_count: 0
  slug: ec2-image-builder-image-build-message-structure
- name: Ec2 Image Builder Image Build Version Arn Structure
  property_count: 0
  slug: ec2-image-builder-image-build-version-arn-structure
- name: Ec2 Image Builder Image Builder Arn Structure
  property_count: 0
  slug: ec2-image-builder-image-builder-arn-structure
- name: Ec2 Image Builder Image Package List Structure
  property_count: 0
  slug: ec2-image-builder-image-package-list-structure
- name: Ec2 Image Builder Image Package Structure
  property_count: 2
  slug: ec2-image-builder-image-package-structure
- name: Ec2 Image Builder Image Pipeline Aggregation Structure
  property_count: 2
  slug: ec2-image-builder-image-pipeline-aggregation-structure
- name: Ec2 Image Builder Image Pipeline Arn Structure
  property_count: 0
  slug: ec2-image-builder-image-pipeline-arn-structure
- name: Ec2 Image Builder Image Pipeline List Structure
  property_count: 0
  slug: ec2-image-builder-image-pipeline-list-structure
- name: Ec2 Image Builder Image Pipeline Structure
  property_count: 18
  slug: ec2-image-builder-image-pipeline-structure
- name: Ec2 Image Builder Image Recipe Arn Structure
  property_count: 0
  slug: ec2-image-builder-image-recipe-arn-structure
- name: Ec2 Image Builder Image Recipe Structure
  property_count: 14
  slug: ec2-image-builder-image-recipe-structure
- name: Ec2 Image Builder Image Recipe Summary List Structure
  property_count: 0
  slug: ec2-image-builder-image-recipe-summary-list-structure
- name: Ec2 Image Builder Image Recipe Summary Structure
  property_count: 7
  slug: ec2-image-builder-image-recipe-summary-structure
- name: Ec2 Image Builder Image Scan Finding Aggregation Structure
  property_count: 4
  slug: ec2-image-builder-image-scan-finding-aggregation-structure
- name: Ec2 Image Builder Image Scan Finding Aggregations List Structure
  property_count: 0
  slug: ec2-image-builder-image-scan-finding-aggregations-list-structure
- name: Ec2 Image Builder Image Scan Finding Structure
  property_count: 14
  slug: ec2-image-builder-image-scan-finding-structure
- name: Ec2 Image Builder Image Scan Findings Filter List Structure
  property_count: 0
  slug: ec2-image-builder-image-scan-findings-filter-list-structure
- name: Ec2 Image Builder Image Scan Findings Filter Structure
  property_count: 2
  slug: ec2-image-builder-image-scan-findings-filter-structure
- name: Ec2 Image Builder Image Scan Findings Filter Values Structure
  property_count: 0
  slug: ec2-image-builder-image-scan-findings-filter-values-structure
- name: Ec2 Image Builder Image Scan Findings List Structure
  property_count: 0
  slug: ec2-image-builder-image-scan-findings-list-structure
- name: Ec2 Image Builder Image Scan State Structure
  property_count: 2
  slug: ec2-image-builder-image-scan-state-structure
- name: Ec2 Image Builder Image Scan Status Structure
  property_count: 0
  slug: ec2-image-builder-image-scan-status-structure
- name: Ec2 Image Builder Image Scanning Configuration Structure
  property_count: 2
  slug: ec2-image-builder-image-scanning-configuration-structure
- name: Ec2 Image Builder Image Source Structure
  property_count: 0
  slug: ec2-image-builder-image-source-structure
- name: Ec2 Image Builder Image State Structure
  property_count: 2
  slug: ec2-image-builder-image-state-structure
- name: Ec2 Image Builder Image Status Structure
  property_count: 0
  slug: ec2-image-builder-image-status-structure
- name: Ec2 Image Builder Image Structure
  property_count: 22
  slug: ec2-image-builder-image-structure
- name: Ec2 Image Builder Image Summary List Structure
  property_count: 0
  slug: ec2-image-builder-image-summary-list-structure
- name: Ec2 Image Builder Image Summary Structure
  property_count: 13
  slug: ec2-image-builder-image-summary-structure
- name: Ec2 Image Builder Image Tests Configuration Structure
  property_count: 2
  slug: ec2-image-builder-image-tests-configuration-structure
- name: Ec2 Image Builder Image Tests Timeout Minutes Structure
  property_count: 0
  slug: ec2-image-builder-image-tests-timeout-minutes-structure
- name: Ec2 Image Builder Image Type Structure
  property_count: 0
  slug: ec2-image-builder-image-type-structure
- name: Ec2 Image Builder Image Version Arn Or Build Version Arn Structure
  property_count: 0
  slug: ec2-image-builder-image-version-arn-or-build-version-arn-structure
- name: Ec2 Image Builder Image Version Arn Structure
  property_count: 0
  slug: ec2-image-builder-image-version-arn-structure
- name: Ec2 Image Builder Image Version List Structure
  property_count: 0
  slug: ec2-image-builder-image-version-list-structure
- name: Ec2 Image Builder Image Version Structure
  property_count: 10
  slug: ec2-image-builder-image-version-structure
- name: Ec2 Image Builder Import Component Request Structure
  property_count: 12
  slug: ec2-image-builder-import-component-request-structure
- name: Ec2 Image Builder Import Component Response Structure
  property_count: 3
  slug: ec2-image-builder-import-component-response-structure
- name: Ec2 Image Builder Import Vm Image Request Structure
  property_count: 8
  slug: ec2-image-builder-import-vm-image-request-structure
- name: Ec2 Image Builder Import Vm Image Response Structure
  property_count: 3
  slug: ec2-image-builder-import-vm-image-response-structure
- name: Ec2 Image Builder Infrastructure Configuration Arn Structure
  property_count: 0
  slug: ec2-image-builder-infrastructure-configuration-arn-structure
- name: Ec2 Image Builder Infrastructure Configuration Structure
  property_count: 16
  slug: ec2-image-builder-infrastructure-configuration-structure
- name: Ec2 Image Builder Infrastructure Configuration Summary List Structure
  property_count: 0
  slug: ec2-image-builder-infrastructure-configuration-summary-list-structure
- name: Ec2 Image Builder Infrastructure Configuration Summary Structure
  property_count: 9
  slug: ec2-image-builder-infrastructure-configuration-summary-structure
- name: Ec2 Image Builder Inline Component Data Structure
  property_count: 0
  slug: ec2-image-builder-inline-component-data-structure
- name: Ec2 Image Builder Inline Docker File Template Structure
  property_count: 0
  slug: ec2-image-builder-inline-docker-file-template-structure
- name: Ec2 Image Builder Inspector Score Details Structure
  property_count: 1
  slug: ec2-image-builder-inspector-score-details-structure
- name: Ec2 Image Builder Instance Block Device Mapping Structure
  property_count: 4
  slug: ec2-image-builder-instance-block-device-mapping-structure
- name: Ec2 Image Builder Instance Block Device Mappings Structure
  property_count: 0
  slug: ec2-image-builder-instance-block-device-mappings-structure
- name: Ec2 Image Builder Instance Configuration Structure
  property_count: 2
  slug: ec2-image-builder-instance-configuration-structure
- name: Ec2 Image Builder Instance Metadata Options Structure
  property_count: 2
  slug: ec2-image-builder-instance-metadata-options-structure
- name: Ec2 Image Builder Instance Profile Name Type Structure
  property_count: 0
  slug: ec2-image-builder-instance-profile-name-type-structure
- name: Ec2 Image Builder Instance Type List Structure
  property_count: 0
  slug: ec2-image-builder-instance-type-list-structure
- name: Ec2 Image Builder Instance Type Structure
  property_count: 0
  slug: ec2-image-builder-instance-type-structure
- name: Ec2 Image Builder Invalid Pagination Token Exception Structure
  property_count: 0
  slug: ec2-image-builder-invalid-pagination-token-exception-structure
- name: Ec2 Image Builder Invalid Parameter Combination Exception Structure
  property_count: 0
  slug: ec2-image-builder-invalid-parameter-combination-exception-structure
- name: Ec2 Image Builder Invalid Parameter Exception Structure
  property_count: 0
  slug: ec2-image-builder-invalid-parameter-exception-structure
- name: Ec2 Image Builder Invalid Parameter Value Exception Structure
  property_count: 0
  slug: ec2-image-builder-invalid-parameter-value-exception-structure
- name: Ec2 Image Builder Invalid Request Exception Structure
  property_count: 0
  slug: ec2-image-builder-invalid-request-exception-structure
- name: Ec2 Image Builder Invalid Version Number Exception Structure
  property_count: 0
  slug: ec2-image-builder-invalid-version-number-exception-structure
- name: Ec2 Image Builder Launch Permission Configuration Structure
  property_count: 4
  slug: ec2-image-builder-launch-permission-configuration-structure
- name: Ec2 Image Builder Launch Template Configuration List Structure
  property_count: 0
  slug: ec2-image-builder-launch-template-configuration-list-structure
- name: Ec2 Image Builder Launch Template Configuration Structure
  property_count: 3
  slug: ec2-image-builder-launch-template-configuration-structure
- name: Ec2 Image Builder Launch Template Id Structure
  property_count: 0
  slug: ec2-image-builder-launch-template-id-structure
- name: Ec2 Image Builder License Configuration Arn List Structure
  property_count: 0
  slug: ec2-image-builder-license-configuration-arn-list-structure
- name: Ec2 Image Builder License Configuration Arn Structure
  property_count: 0
  slug: ec2-image-builder-license-configuration-arn-structure
- name: Ec2 Image Builder List Component Build Versions Request Structure
  property_count: 3
  slug: ec2-image-builder-list-component-build-versions-request-structure
- name: Ec2 Image Builder List Component Build Versions Response Structure
  property_count: 3
  slug: ec2-image-builder-list-component-build-versions-response-structure
- name: Ec2 Image Builder List Components Request Structure
  property_count: 5
  slug: ec2-image-builder-list-components-request-structure
- name: Ec2 Image Builder List Components Response Structure
  property_count: 3
  slug: ec2-image-builder-list-components-response-structure
- name: Ec2 Image Builder List Container Recipes Request Structure
  property_count: 4
  slug: ec2-image-builder-list-container-recipes-request-structure
- name: Ec2 Image Builder List Container Recipes Response Structure
  property_count: 3
  slug: ec2-image-builder-list-container-recipes-response-structure
- name: Ec2 Image Builder List Distribution Configurations Request Structure
  property_count: 3
  slug: ec2-image-builder-list-distribution-configurations-request-structure
- name: Ec2 Image Builder List Distribution Configurations Response Structure
  property_count: 3
  slug: ec2-image-builder-list-distribution-configurations-response-structure
- name: Ec2 Image Builder List Image Build Versions Request Structure
  property_count: 4
  slug: ec2-image-builder-list-image-build-versions-request-structure
- name: Ec2 Image Builder List Image Build Versions Response Structure
  property_count: 3
  slug: ec2-image-builder-list-image-build-versions-response-structure
- name: Ec2 Image Builder List Image Packages Request Structure
  property_count: 3
  slug: ec2-image-builder-list-image-packages-request-structure
- name: Ec2 Image Builder List Image Packages Response Structure
  property_count: 3
  slug: ec2-image-builder-list-image-packages-response-structure
- name: Ec2 Image Builder List Image Pipeline Images Request Structure
  property_count: 4
  slug: ec2-image-builder-list-image-pipeline-images-request-structure
- name: Ec2 Image Builder List Image Pipeline Images Response Structure
  property_count: 3
  slug: ec2-image-builder-list-image-pipeline-images-response-structure
- name: Ec2 Image Builder List Image Pipelines Request Structure
  property_count: 3
  slug: ec2-image-builder-list-image-pipelines-request-structure
- name: Ec2 Image Builder List Image Pipelines Response Structure
  property_count: 3
  slug: ec2-image-builder-list-image-pipelines-response-structure
- name: Ec2 Image Builder List Image Recipes Request Structure
  property_count: 4
  slug: ec2-image-builder-list-image-recipes-request-structure
- name: Ec2 Image Builder List Image Recipes Response Structure
  property_count: 3
  slug: ec2-image-builder-list-image-recipes-response-structure
- name: Ec2 Image Builder List Image Scan Finding Aggregations Request Structure
  property_count: 2
  slug: ec2-image-builder-list-image-scan-finding-aggregations-request-structure
- name: Ec2 Image Builder List Image Scan Finding Aggregations Response Structure
  property_count: 4
  slug: ec2-image-builder-list-image-scan-finding-aggregations-response-structure
- name: Ec2 Image Builder List Image Scan Findings Request Structure
  property_count: 3
  slug: ec2-image-builder-list-image-scan-findings-request-structure
- name: Ec2 Image Builder List Image Scan Findings Response Structure
  property_count: 3
  slug: ec2-image-builder-list-image-scan-findings-response-structure
- name: Ec2 Image Builder List Images Request Structure
  property_count: 6
  slug: ec2-image-builder-list-images-request-structure
- name: Ec2 Image Builder List Images Response Structure
  property_count: 3
  slug: ec2-image-builder-list-images-response-structure
- name: Ec2 Image Builder List Infrastructure Configurations Request Structure
  property_count: 3
  slug: ec2-image-builder-list-infrastructure-configurations-request-structure
- name: Ec2 Image Builder List Infrastructure Configurations Response Structure
  property_count: 3
  slug: ec2-image-builder-list-infrastructure-configurations-response-structure
- name: Ec2 Image Builder List Tags For Resource Request Structure
  property_count: 0
  slug: ec2-image-builder-list-tags-for-resource-request-structure
- name: Ec2 Image Builder List Tags For Resource Response Structure
  property_count: 1
  slug: ec2-image-builder-list-tags-for-resource-response-structure
- name: Ec2 Image Builder List Workflow Executions Request Structure
  property_count: 3
  slug: ec2-image-builder-list-workflow-executions-request-structure
- name: Ec2 Image Builder List Workflow Executions Response Structure
  property_count: 5
  slug: ec2-image-builder-list-workflow-executions-response-structure
- name: Ec2 Image Builder List Workflow Step Executions Request Structure
  property_count: 3
  slug: ec2-image-builder-list-workflow-step-executions-request-structure
- name: Ec2 Image Builder List Workflow Step Executions Response Structure
  property_count: 7
  slug: ec2-image-builder-list-workflow-step-executions-response-structure
- name: Ec2 Image Builder Logging Structure
  property_count: 1
  slug: ec2-image-builder-logging-structure
- name: Ec2 Image Builder Max Parallel Launches Structure
  property_count: 0
  slug: ec2-image-builder-max-parallel-launches-structure
- name: Ec2 Image Builder Non Empty String List Structure
  property_count: 0
  slug: ec2-image-builder-non-empty-string-list-structure
- name: Ec2 Image Builder Non Empty String Structure
  property_count: 0
  slug: ec2-image-builder-non-empty-string-structure
- name: Ec2 Image Builder Non Negative Double Structure
  property_count: 0
  slug: ec2-image-builder-non-negative-double-structure
- name: Ec2 Image Builder Nullable Boolean Structure
  property_count: 0
  slug: ec2-image-builder-nullable-boolean-structure
- name: Ec2 Image Builder Organization Arn List Structure
  property_count: 0
  slug: ec2-image-builder-organization-arn-list-structure
- name: Ec2 Image Builder Organization Arn Structure
  property_count: 0
  slug: ec2-image-builder-organization-arn-structure
- name: Ec2 Image Builder Organizational Unit Arn List Structure
  property_count: 0
  slug: ec2-image-builder-organizational-unit-arn-list-structure
- name: Ec2 Image Builder Organizational Unit Arn Structure
  property_count: 0
  slug: ec2-image-builder-organizational-unit-arn-structure
- name: Ec2 Image Builder Os Version List Structure
  property_count: 0
  slug: ec2-image-builder-os-version-list-structure
- name: Ec2 Image Builder Os Version Structure
  property_count: 0
  slug: ec2-image-builder-os-version-structure
- name: Ec2 Image Builder Output Resources Structure
  property_count: 2
  slug: ec2-image-builder-output-resources-structure
- name: Ec2 Image Builder Ownership Structure
  property_count: 0
  slug: ec2-image-builder-ownership-structure
- name: Ec2 Image Builder Package Architecture Structure
  property_count: 0
  slug: ec2-image-builder-package-architecture-structure
- name: Ec2 Image Builder Package Epoch Structure
  property_count: 0
  slug: ec2-image-builder-package-epoch-structure
- name: Ec2 Image Builder Package Vulnerability Details Structure
  property_count: 10
  slug: ec2-image-builder-package-vulnerability-details-structure
- name: Ec2 Image Builder Pagination Token Structure
  property_count: 0
  slug: ec2-image-builder-pagination-token-structure
- name: Ec2 Image Builder Pipeline Execution Start Condition Structure
  property_count: 0
  slug: ec2-image-builder-pipeline-execution-start-condition-structure
- name: Ec2 Image Builder Pipeline Status Structure
  property_count: 0
  slug: ec2-image-builder-pipeline-status-structure
- name: Ec2 Image Builder Platform Structure
  property_count: 0
  slug: ec2-image-builder-platform-structure
- name: Ec2 Image Builder Put Component Policy Request Structure
  property_count: 2
  slug: ec2-image-builder-put-component-policy-request-structure
- name: Ec2 Image Builder Put Component Policy Response Structure
  property_count: 2
  slug: ec2-image-builder-put-component-policy-response-structure
- name: Ec2 Image Builder Put Container Recipe Policy Request Structure
  property_count: 2
  slug: ec2-image-builder-put-container-recipe-policy-request-structure
- name: Ec2 Image Builder Put Container Recipe Policy Response Structure
  property_count: 2
  slug: ec2-image-builder-put-container-recipe-policy-response-structure
- name: Ec2 Image Builder Put Image Policy Request Structure
  property_count: 2
  slug: ec2-image-builder-put-image-policy-request-structure
- name: Ec2 Image Builder Put Image Policy Response Structure
  property_count: 2
  slug: ec2-image-builder-put-image-policy-response-structure
- name: Ec2 Image Builder Put Image Recipe Policy Request Structure
  property_count: 2
  slug: ec2-image-builder-put-image-recipe-policy-request-structure
- name: Ec2 Image Builder Put Image Recipe Policy Response Structure
  property_count: 2
  slug: ec2-image-builder-put-image-recipe-policy-response-structure
- name: Ec2 Image Builder Region List Structure
  property_count: 0
  slug: ec2-image-builder-region-list-structure
- name: Ec2 Image Builder Remediation Recommendation Structure
  property_count: 2
  slug: ec2-image-builder-remediation-recommendation-structure
- name: Ec2 Image Builder Remediation Structure
  property_count: 1
  slug: ec2-image-builder-remediation-structure
- name: Ec2 Image Builder Resource Already Exists Exception Structure
  property_count: 0
  slug: ec2-image-builder-resource-already-exists-exception-structure
- name: Ec2 Image Builder Resource Dependency Exception Structure
  property_count: 0
  slug: ec2-image-builder-resource-dependency-exception-structure
- name: Ec2 Image Builder Resource In Use Exception Structure
  property_count: 0
  slug: ec2-image-builder-resource-in-use-exception-structure
- name: Ec2 Image Builder Resource Name Structure
  property_count: 0
  slug: ec2-image-builder-resource-name-structure
- name: Ec2 Image Builder Resource Not Found Exception Structure
  property_count: 0
  slug: ec2-image-builder-resource-not-found-exception-structure
- name: Ec2 Image Builder Resource Policy Document Structure
  property_count: 0
  slug: ec2-image-builder-resource-policy-document-structure
- name: Ec2 Image Builder Resource Tag Map Structure
  property_count: 0
  slug: ec2-image-builder-resource-tag-map-structure
- name: Ec2 Image Builder Restricted Integer Structure
  property_count: 0
  slug: ec2-image-builder-restricted-integer-structure
- name: Ec2 Image Builder S3 Export Configuration Structure
  property_count: 4
  slug: ec2-image-builder-s3-export-configuration-structure
- name: Ec2 Image Builder S3 Logs Structure
  property_count: 2
  slug: ec2-image-builder-s3-logs-structure
- name: Ec2 Image Builder Schedule Structure
  property_count: 3
  slug: ec2-image-builder-schedule-structure
- name: Ec2 Image Builder Security Group Ids Structure
  property_count: 0
  slug: ec2-image-builder-security-group-ids-structure
- name: Ec2 Image Builder Service Exception Structure
  property_count: 0
  slug: ec2-image-builder-service-exception-structure
- name: Ec2 Image Builder Service Quota Exceeded Exception Structure
  property_count: 0
  slug: ec2-image-builder-service-quota-exceeded-exception-structure
- name: Ec2 Image Builder Service Unavailable Exception Structure
  property_count: 0
  slug: ec2-image-builder-service-unavailable-exception-structure
- name: Ec2 Image Builder Severity Count Number Structure
  property_count: 0
  slug: ec2-image-builder-severity-count-number-structure
- name: Ec2 Image Builder Severity Counts Structure
  property_count: 4
  slug: ec2-image-builder-severity-counts-structure
- name: Ec2 Image Builder Sns Topic Arn Structure
  property_count: 0
  slug: ec2-image-builder-sns-topic-arn-structure
- name: Ec2 Image Builder Source Layer Hash Structure
  property_count: 0
  slug: ec2-image-builder-source-layer-hash-structure
- name: Ec2 Image Builder Start Image Pipeline Execution Request Structure
  property_count: 2
  slug: ec2-image-builder-start-image-pipeline-execution-request-structure
- name: Ec2 Image Builder Start Image Pipeline Execution Response Structure
  property_count: 3
  slug: ec2-image-builder-start-image-pipeline-execution-response-structure
- name: Ec2 Image Builder String List Structure
  property_count: 0
  slug: ec2-image-builder-string-list-structure
- name: Ec2 Image Builder Systems Manager Agent Structure
  property_count: 1
  slug: ec2-image-builder-systems-manager-agent-structure
- name: Ec2 Image Builder Tag Key List Structure
  property_count: 0
  slug: ec2-image-builder-tag-key-list-structure
- name: Ec2 Image Builder Tag Key Structure
  property_count: 0
  slug: ec2-image-builder-tag-key-structure
- name: Ec2 Image Builder Tag Map Structure
  property_count: 0
  slug: ec2-image-builder-tag-map-structure
- name: Ec2 Image Builder Tag Resource Request Structure
  property_count: 1
  slug: ec2-image-builder-tag-resource-request-structure
- name: Ec2 Image Builder Tag Resource Response Structure
  property_count: 0
  slug: ec2-image-builder-tag-resource-response-structure
- name: Ec2 Image Builder Tag Value Structure
  property_count: 0
  slug: ec2-image-builder-tag-value-structure
- name: Ec2 Image Builder Target Container Repository Structure
  property_count: 2
  slug: ec2-image-builder-target-container-repository-structure
- name: Ec2 Image Builder Target Resource Count Structure
  property_count: 0
  slug: ec2-image-builder-target-resource-count-structure
- name: Ec2 Image Builder Timezone Structure
  property_count: 0
  slug: ec2-image-builder-timezone-structure
- name: Ec2 Image Builder Untag Resource Request Structure
  property_count: 0
  slug: ec2-image-builder-untag-resource-request-structure
- name: Ec2 Image Builder Untag Resource Response Structure
  property_count: 0
  slug: ec2-image-builder-untag-resource-response-structure
- name: Ec2 Image Builder Update Distribution Configuration Request Structure
  property_count: 4
  slug: ec2-image-builder-update-distribution-configuration-request-structure
- name: Ec2 Image Builder Update Distribution Configuration Response Structure
  property_count: 3
  slug: ec2-image-builder-update-distribution-configuration-response-structure
- name: Ec2 Image Builder Update Image Pipeline Request Structure
  property_count: 12
  slug: ec2-image-builder-update-image-pipeline-request-structure
- name: Ec2 Image Builder Update Image Pipeline Response Structure
  property_count: 3
  slug: ec2-image-builder-update-image-pipeline-response-structure
- name: Ec2 Image Builder Update Infrastructure Configuration Request Structure
  property_count: 13
  slug: ec2-image-builder-update-infrastructure-configuration-request-structure
- name: Ec2 Image Builder Update Infrastructure Configuration Response Structure
  property_count: 3
  slug: ec2-image-builder-update-infrastructure-configuration-response-structure
- name: Ec2 Image Builder Uri Structure
  property_count: 0
  slug: ec2-image-builder-uri-structure
- name: Ec2 Image Builder User Data Override Structure
  property_count: 0
  slug: ec2-image-builder-user-data-override-structure
- name: Ec2 Image Builder Version Number Structure
  property_count: 0
  slug: ec2-image-builder-version-number-structure
- name: Ec2 Image Builder Vulnerability Id Aggregation Structure
  property_count: 2
  slug: ec2-image-builder-vulnerability-id-aggregation-structure
- name: Ec2 Image Builder Vulnerability Id List Structure
  property_count: 0
  slug: ec2-image-builder-vulnerability-id-list-structure
- name: Ec2 Image Builder Vulnerability Id Structure
  property_count: 0
  slug: ec2-image-builder-vulnerability-id-structure
- name: Ec2 Image Builder Vulnerable Package List Structure
  property_count: 0
  slug: ec2-image-builder-vulnerable-package-list-structure
- name: Ec2 Image Builder Vulnerable Package Structure
  property_count: 10
  slug: ec2-image-builder-vulnerable-package-structure
- name: Ec2 Image Builder Workflow Build Version Arn Structure
  property_count: 0
  slug: ec2-image-builder-workflow-build-version-arn-structure
- name: Ec2 Image Builder Workflow Execution Id Structure
  property_count: 0
  slug: ec2-image-builder-workflow-execution-id-structure
- name: Ec2 Image Builder Workflow Execution Message Structure
  property_count: 0
  slug: ec2-image-builder-workflow-execution-message-structure
- name: Ec2 Image Builder Workflow Execution Metadata Structure
  property_count: 11
  slug: ec2-image-builder-workflow-execution-metadata-structure
- name: Ec2 Image Builder Workflow Execution Status Structure
  property_count: 0
  slug: ec2-image-builder-workflow-execution-status-structure
- name: Ec2 Image Builder Workflow Executions List Structure
  property_count: 0
  slug: ec2-image-builder-workflow-executions-list-structure
- name: Ec2 Image Builder Workflow Step Action Structure
  property_count: 0
  slug: ec2-image-builder-workflow-step-action-structure
- name: Ec2 Image Builder Workflow Step Count Structure
  property_count: 0
  slug: ec2-image-builder-workflow-step-count-structure
- name: Ec2 Image Builder Workflow Step Description Structure
  property_count: 0
  slug: ec2-image-builder-workflow-step-description-structure
- name: Ec2 Image Builder Workflow Step Execution Id Structure
  property_count: 0
  slug: ec2-image-builder-workflow-step-execution-id-structure
- name: Ec2 Image Builder Workflow Step Execution Rollback Status Structure
  property_count: 0
  slug: ec2-image-builder-workflow-step-execution-rollback-status-structure
- name: Ec2 Image Builder Workflow Step Execution Status Structure
  property_count: 0
  slug: ec2-image-builder-workflow-step-execution-status-structure
- name: Ec2 Image Builder Workflow Step Executions List Structure
  property_count: 0
  slug: ec2-image-builder-workflow-step-executions-list-structure
- name: Ec2 Image Builder Workflow Step Inputs Structure
  property_count: 0
  slug: ec2-image-builder-workflow-step-inputs-structure
- name: Ec2 Image Builder Workflow Step Message Structure
  property_count: 0
  slug: ec2-image-builder-workflow-step-message-structure
- name: Ec2 Image Builder Workflow Step Metadata Structure
  property_count: 11
  slug: ec2-image-builder-workflow-step-metadata-structure
- name: Ec2 Image Builder Workflow Step Name Structure
  property_count: 0
  slug: ec2-image-builder-workflow-step-name-structure
- name: Ec2 Image Builder Workflow Step Outputs Structure
  property_count: 0
  slug: ec2-image-builder-workflow-step-outputs-structure
- name: Ec2 Image Builder Workflow Step Timeout Seconds Integer Structure
  property_count: 0
  slug: ec2-image-builder-workflow-step-timeout-seconds-integer-structure
- name: Ec2 Image Builder Workflow Type Structure
  property_count: 0
  slug: ec2-image-builder-workflow-type-structure
jsonld:
- class_count: 50
  name: Amazon Ec2 Image Builder Context
  property_count: 200
  slug: amazon-ec2-image-builder-context
layout: provider
mcp_servers:
- description: ''
  name: Amazon EC2 Image Builder MCP
  slug: amazon-ec2-image-builder-mcp
modified: '2026-09-16'
name: Amazon EC2 Image Builder
nav: Providers
network: true
overview: 'Amazon EC2 Image Builder is listed with 55 APIs on the [APIs.io](https://apis.io/) network, including CancelImageCreation API, CreateComponent API, CreateContainerRecipe API, and 52 more. Tagged areas include Amazon Web Services, Automation, Container Images, EC2, and Image Building.


  The Amazon EC2 Image Builder catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  Amazon EC2 Image Builder''s developer surface includes CLI, changelog, getting-started guide, authentication, developer portal, documentation, support, and 65 more developer resources.'
plans:
- name: Amazon EC2 Image Builder Plans Pricing
  plan_count: 1
  slug: amazon-ec2-image-builder-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 16
  name: Amazon EC2 Image Builder Rate Limits
  slug: amazon-ec2-image-builder-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Amazon EC2 Image Builder — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: amazon-ec2-image-builder-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Amazon EC2 Image Builder API Rules
  rule_count: 60
  severity_counts:
    error: 55
    hint: 0
    info: 1
    warn: 4
  slug: amazon-ec2-image-builder-rules
- authorship: generated
  effective_rule_count: 65
  extends:
  - spectral:oas
  name: Amazon EC2 Image Builder API Rules
  rule_count: 24
  severity_counts:
    error: 10
    hint: 0
    info: 1
    warn: 13
  slug: amazon-ec2-image-builder-spectral-rules
score:
  band: exemplar
  composite: 76.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.24
      facet: regulatory
      mean: 15.1
      score: 36.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 73.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 75.97
  coverage:
    artifact_dirs: 46
    catalog_earned: 89.0
    catalog_earned_first_party: 20.0
    catalog_gap: 26.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 31.8
    contract_quality: 87.4
    developer_ergonomics: 80.2
    discoverability: 88.3
    operational_transparency: 71.4
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 76.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 55
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/amazon-ec2-image-builder/amazon-ec2-image-builder-2026-07-25T200008.png
security:
- kind: authentication
  name: Amazon EC2 Image Builder Authentication
  slug: amazon-ec2-image-builder-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Amazon EC2 Image Builder Domain Security
  slug: amazon-ec2-image-builder-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Amazon EC2 Image Builder Vulnerability Disclosure
  slug: amazon-ec2-image-builder-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Amazon EC2 Image Builder Trust Center
  slug: amazon-ec2-image-builder-trust-center
  summary_line: PCI DSS, HIPAA, FedRAMP, GDPR, FIPS 140
slug: amazon-ec2-image-builder
tags:
- Amazon Web Services
- Automation
- Container Images
- EC2
- Image Building
- Virtual Machine Images
use_cases:
- description: Create and maintain standardized, secure, and up-to-date base AMIs for all EC2 workloads across the organization.
  name: Golden AMI Management
- description: Automatically rebuild images with the latest OS security patches and distribute them across regions.
  name: Security Patch Automation
- description: Apply CIS or STIG security benchmarks to create compliant images for regulated environments.
  name: Compliance Image Hardening
- description: Maintain secure, up-to-date container base images and publish them to ECR for development teams.
  name: Container Base Image Management
- description: Build images in a central account and distribute them to multiple AWS accounts and regions.
  name: Multi-Account Image Sharing
website: https://aws.amazon.com/image-builder/
---
