---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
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
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 41.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 57
  human_in_the_loop: 2
  name: Amazon Rekognition Agentic Access
  operation_count: 80
  slug: amazon-rekognition-agentic-access
  summary_line: 80 operations · 57 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://rekognition.us-east-1.amazonaws.com
  baseurl_source: declared
  description: Identify celebrities in images and videos.
  name: Amazon Rekognition Celebrity Recognition API
  phrasing_intents:
  - id: recognizeCelebrities
    intent: Recognize celebrities in an image
    question: Which celebrities are in this photo?
  - id: GetCelebrityRecognition
    intent: Get celebrity recognition results for a video
    question: How do I get the celebrities detected in a celebrity recognition video analysis?
  - id: StartCelebrityRecognition
    intent: Start celebrity recognition on a video
    question: How do I detect celebrities in a stored video?
  phrasing_ops: 3
  slug: amazon-rekognition-celebrity-recognition-api
- baseURL: https://rekognition.us-east-1.amazonaws.com
  baseurl_source: declared
  description: Detect inappropriate or explicit content.
  name: Amazon Rekognition Content Moderation API
  phrasing_intents:
  - id: detectModerationLabels
    intent: Detect unsafe content in an image
    question: Can I check a single image for nudity or suggestive content?
  - id: GetContentModeration
    intent: Get a video's moderation results
    question: Has the inappropriate content analysis on my video finished?
  - id: StartContentModeration
    intent: Start video content moderation
    question: How do I moderate a stored video for inappropriate content?
  phrasing_ops: 3
  slug: amazon-rekognition-content-moderation-api
- baseURL: https://rekognition.us-east-1.amazonaws.com
  baseurl_source: declared
  description: Train and use custom image classifiers.
  name: Amazon Rekognition Custom Labels API
  phrasing_intents:
  - id: detectCustomLabels
    intent: Detect custom labels in an image
    question: How do I detect custom labels in a photo with my Rekognition Custom Labels model?
  phrasing_ops: 1
  slug: amazon-rekognition-custom-labels-api
- baseURL: https://rekognition.us-east-1.amazonaws.com
  baseurl_source: declared
  description: Create and manage searchable face collections.
  name: Amazon Rekognition Face Collections API
  phrasing_intents:
  - id: createCollection
    intent: Create a face collection
    question: How do I create a new collection to store faces for a user?
  - id: listCollections
    intent: List face collections
    question: Which face collections exist in my account?
  - id: indexFaces
    intent: Add faces to a collection
    question: How do I add detected faces from an image to a Rekognition collection?
  phrasing_ops: 3
  slug: amazon-rekognition-face-collections-api
- baseURL: https://rekognition.us-east-1.amazonaws.com
  baseurl_source: declared
  description: Verify that a user is physically present during identity verification.
  name: Amazon Rekognition Face Liveness API
  phrasing_intents:
  - id: createFaceLivenessSession
    intent: Start a face liveness session
    question: How do I start a face liveness session for identity verification?
  - id: getFaceLivenessSessionResults
    intent: Get the results of a face liveness session
    question: What was the liveness confidence score for a session?
  phrasing_ops: 2
  slug: amazon-rekognition-face-liveness-api
- baseURL: https://rekognition.us-east-1.amazonaws.com
  baseurl_source: declared
  description: Search for matching faces within collections.
  name: Amazon Rekognition Face Search API
  phrasing_intents:
  - id: searchFacesByImage
    intent: Find faces in a collection from an image
    question: How do I find people in a collection whose faces match the largest face in an image?
  - id: GetFaceSearch
    intent: Get results of a face search in a video
    question: How do I get the faces found in a video that match people in my collection?
  - id: StartFaceSearch
    intent: Search a video for faces in a collection
    question: How do I find people in a stored video by matching them against my face collection?
  phrasing_ops: 3
  slug: amazon-rekognition-face-search-api
- baseURL: https://rekognition.us-east-1.amazonaws.com
  baseurl_source: declared
  description: Detect and analyze faces with detailed attributes.
  name: Amazon Rekognition Facial Analysis API
  phrasing_intents:
  - id: detectFaces
    intent: Detect faces in an image
    question: How do I detect the faces in an image?
  - id: compareFaces
    intent: Compare faces between two images
    question: Can I compare a face in one image to faces in another?
  phrasing_ops: 2
  slug: amazon-rekognition-facial-analysis-api
- baseURL: https://rekognition.us-east-1.amazonaws.com
  baseurl_source: declared
  description: Detect labels, objects, scenes, and concepts in images.
  name: Amazon Rekognition Image Analysis API
  phrasing_intents:
  - id: detectLabels
    intent: Detect labels in an image
    question: What objects, people and events does Rekognition see in my image?
  phrasing_ops: 1
  slug: amazon-rekognition-image-analysis-api
- baseURL: https://rekognition.us-east-1.amazonaws.com
  baseurl_source: declared
  description: Asynchronous analysis of videos stored in Amazon S3.
  name: Amazon Rekognition Stored Video Analysis API
  phrasing_intents:
  - id: startLabelDetection
    intent: Detect labels in a stored video
    question: How do I detect labels in a video stored in S3?
  - id: getLabelDetection
    intent: Get label detection results for a video
    question: How do I get the labels detected in a video after starting label detection?
  phrasing_ops: 2
  slug: amazon-rekognition-stored-video-analysis-api
- baseURL: https://rekognition.us-east-1.amazonaws.com
  baseurl_source: declared
  description: Detect and extract text from images and videos.
  name: Amazon Rekognition Text Detection API
  phrasing_intents:
  - id: detectText
    intent: Detect text in an image
    question: How do I extract the text that appears in a photo?
  - id: GetTextDetection
    intent: Get text detection results from a video job
    question: How do I get the text detected in a video after the job finishes?
  - id: StartTextDetection
    intent: Start text detection on a stored video
    question: How do I detect text in a video stored in my S3 bucket?
  phrasing_ops: 3
  slug: amazon-rekognition-text-detection-api
- baseURL: https://rekognition.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Rekognition Dataset API from Amazon Rekognition — 3 operation(s) for rekognition dataset.
  name: Amazon Rekognition Rekognition Dataset API
  phrasing_intents:
  - id: CreateDataset
    intent: Create a Custom Labels dataset
    question: How do I create a training dataset for a Custom Labels project?
  - id: DeleteDataset
    intent: Delete a Custom Labels dataset
    question: How do I delete a Custom Labels dataset?
  - id: DescribeDataset
    intent: Describe a Custom Labels dataset
    question: What is the status and statistics of a Custom Labels dataset?
  phrasing_ops: 3
  slug: amazon-rekognition-dataset-api
- baseURL: https://rekognition.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Rekognition Face API from Amazon Rekognition — 6 operation(s) for rekognition face.
  name: Amazon Rekognition Rekognition Face API
  phrasing_intents:
  - id: AssociateFaces
    intent: Associate faces with a user ID
    question: How do I link a face to a user ID so I can identify them later?
  - id: DeleteFaces
    intent: Delete faces from a collection
    question: How do I remove specific faces from a collection?
  - id: DisassociateFaces
    intent: Remove faces from a user ID
    question: How do I unlink a face from a user ID?
  - id: ListFaces
    intent: List faces in a collection
    question: Which faces are stored in my collection?
  - id: SearchFaces
    intent: Find faces matching a face ID
    question: How do I find which faces in a collection match a given face ID?
  phrasing_ops: 5
  slug: amazon-rekognition-face-api
- baseURL: https://rekognition.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Rekognition Media Analysis Job API from Amazon Rekognition — 3 operation(s) for rekognition media analysis job.
  name: Amazon Rekognition Rekognition Media Analysis Job API
  phrasing_intents:
  - id: GetMediaAnalysisJob
    intent: Get results of a media analysis job
    question: How do I get the results of a media analysis job?
  - id: ListMediaAnalysisJobs
    intent: List media analysis jobs
    question: Which media analysis jobs have I started?
  - id: StartMediaAnalysisJob
    intent: Start a media analysis job
    question: How do I start a media analysis job on a manifest file?
  phrasing_ops: 3
  slug: amazon-rekognition-media-analysis-job-api
- baseURL: https://rekognition.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Rekognition Operations API from Amazon Rekognition — 21 operation(s) for rekognition operations.
  name: Amazon Rekognition Rekognition Operations API
  phrasing_intents:
  - id: CopyProjectVersion
    intent: Copy a Custom Labels model version
    question: How do I copy a trained Custom Labels model version to another project?
  - id: DetectProtectiveEquipment
    intent: Detect PPE worn by people in an image
    question: How do I check whether people in a photo are wearing face masks or gloves?
  - id: DistributeDatasetEntries
    intent: Split a Custom Labels training dataset
    question: How do I move 20% of my training dataset images into the test dataset?
  - id: DeleteCollection
    intent: Delete a face collection
    question: How do I delete a collection and all the faces it contains?
  - id: DescribeCollection
    intent: Describe a face collection
    question: How many faces are indexed in a collection?
  - id: GetCelebrityInfo
    intent: Get information about a celebrity
    question: How do I get the name and web links for a celebrity ID?
  - id: GetFaceDetection
    intent: Get face detection results for a video job
    question: How do I retrieve the face detection results from a video analysis job?
  - id: StartFaceDetection
    intent: Start face detection in a video
    question: How do I detect faces in a stored video?
  phrasing_ops: 18
  slug: amazon-rekognition-operations-api
- baseURL: https://rekognition.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Rekognition Project API from Amazon Rekognition — 3 operation(s) for rekognition project.
  name: Amazon Rekognition Rekognition Project API
  phrasing_intents:
  - id: CreateProject
    intent: Create a Rekognition project
    question: How do I create a project for custom labels or adapters?
  - id: DeleteProject
    intent: Delete a Rekognition project
    question: How do I delete a project that is no longer used?
  - id: DescribeProjects
    intent: List Rekognition projects
    question: Which Rekognition projects do I have?
  phrasing_ops: 3
  slug: amazon-rekognition-project-api
- baseURL: https://rekognition.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Rekognition Project Policy API from Amazon Rekognition — 3 operation(s) for rekognition project policy.
  name: Amazon Rekognition Rekognition Project Policy API
  phrasing_intents:
  - id: DeleteProjectPolicy
    intent: Delete a project policy
    question: How do I revoke a policy attached to a Custom Labels project?
  - id: ListProjectPolicies
    intent: List policies attached to a project
    question: Which policies are attached to my Custom Labels project?
  - id: PutProjectPolicy
    intent: Attach a policy to a project
    question: How do I let a trusted account copy a model from my project?
  phrasing_ops: 3
  slug: amazon-rekognition-project-policy-api
- baseURL: https://rekognition.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Rekognition Project Version API from Amazon Rekognition — 5 operation(s) for rekognition project version.
  name: Amazon Rekognition Rekognition Project Version API
  phrasing_intents:
  - id: CreateProjectVersion
    intent: Create a version of a Rekognition Custom Labels project
    question: How do I train a new version of a Rekognition Custom Labels model?
  - id: DeleteProjectVersion
    intent: Delete a Rekognition project version
    question: How do I delete a Rekognition Custom Labels model version?
  - id: DescribeProjectVersions
    intent: Describe versions of a Rekognition project
    question: What is the status of each version of my Rekognition project?
  - id: StartProjectVersion
    intent: Start a running Rekognition Custom Labels model
    question: How do I start a trained Custom Labels model so I can detect labels in images?
  - id: StopProjectVersion
    intent: Stop a running Rekognition Custom Labels model
    question: How do I stop a running Custom Labels model to stop being charged?
  phrasing_ops: 5
  slug: amazon-rekognition-project-version-api
- baseURL: https://rekognition.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Rekognition Stream Processor API from Amazon Rekognition — 7 operation(s) for rekognition stream processor.
  name: Amazon Rekognition Rekognition Stream Processor API
  phrasing_intents:
  - id: CreateStreamProcessor
    intent: Create a stream processor for live video analysis
    question: How do I detect faces or labels in a live video stream with Rekognition?
  - id: DeleteStreamProcessor
    intent: Delete a stream processor
    question: How do I delete a stream processor I no longer need?
  - id: DescribeStreamProcessor
    intent: Get details of a stream processor
    question: What input, output and status does a stream processor have?
  - id: ListStreamProcessors
    intent: List stream processors
    question: Which stream processors have I created?
  - id: StartStreamProcessor
    intent: Start a stream processor
    question: How do I start a stream processor that's already been created?
  - id: StopStreamProcessor
    intent: Stop a running stream processor
    question: How do I stop a stream processor that's running?
  - id: UpdateStreamProcessor
    intent: Update a stream processor
    question: Can I change the settings of a stream processor after creating it?
  phrasing_ops: 7
  slug: amazon-rekognition-stream-processor-api
- baseURL: https://rekognition.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Rekognition User API from Amazon Rekognition — 5 operation(s) for rekognition user.
  name: Amazon Rekognition Rekognition User API
  phrasing_intents:
  - id: CreateUser
    intent: Add a user to a collection
    question: How do I add a person to a Rekognition collection by their user ID?
  - id: DeleteUser
    intent: Delete a user from a collection
    question: How do I remove a user from a collection?
  - id: ListUsers
    intent: List users in a collection
    question: Which users are in my collection?
  - id: SearchUsers
    intent: Find users by face ID or user ID
    question: How do I find which user a face ID belongs to?
  - id: SearchUsersByImage
    intent: Find users matching a face in an image
    question: How do I find which users match a face in a photo?
  phrasing_ops: 5
  slug: amazon-rekognition-user-api
arazzos:
- description: Recognize celebrities in an image and then label the same image for scene context.
  name: Amazon Rekognition Celebrity Scene Context
  slug: amazon-rekognition-celebrity-scene-context-workflow
- description: Run a Custom Labels model on an image and then screen the same image for unsafe content.
  name: Amazon Rekognition Custom Labels and Moderate
  slug: amazon-rekognition-custom-labels-and-moderate-workflow
- description: Confirm a face exists in the source image, then compare it against every face in a target image.
  name: Amazon Rekognition Detect then Compare Faces
  slug: amazon-rekognition-detect-then-compare-faces-workflow
- description: Create a face collection, index a face into it, then search the collection by a query image.
  name: Amazon Rekognition Enroll and Search a Face
  slug: amazon-rekognition-enroll-and-search-face-workflow
- description: Create a Face Liveness session, then poll for its results until a terminal status is reached.
  name: Amazon Rekognition Face Liveness Session
  slug: amazon-rekognition-face-liveness-session-workflow
- description: Detect general labels in an image and then screen the same image for unsafe content.
  name: Amazon Rekognition Label and Moderate an Image
  slug: amazon-rekognition-label-and-moderate-image-workflow
- description: Detect a face and check its quality, then index it into a collection only when a face is present.
  name: Amazon Rekognition Quality Gated Enrollment
  slug: amazon-rekognition-quality-gated-enrollment-workflow
- description: List collections, branch to create the collection only if missing, then index a face into it.
  name: Amazon Rekognition Reuse or Create Collection then Enroll
  slug: amazon-rekognition-reuse-or-create-collection-enroll-workflow
- description: Extract text from an image and then screen the same image for unsafe content.
  name: Amazon Rekognition Text and Moderation Screen
  slug: amazon-rekognition-text-and-moderation-screen-workflow
- description: Detect a face in an image to confirm a single subject, then search a collection to verify identity.
  name: Amazon Rekognition Verify a Face Against a Collection
  slug: amazon-rekognition-verify-face-against-collection-workflow
- description: Start an asynchronous video label detection job, poll until it succeeds, then read the results.
  name: Amazon Rekognition Video Label Detection Job
  slug: amazon-rekognition-video-label-detection-job-workflow
artifact_total: 271
collections:
- collection_type: postman
  name: Amazon Rekognition
  slug: postman-amazon-rekognition
- collection_type: open
  name: Amazon Rekognition Celebrity Recognition API
  slug: open-amazon-rekognition-celebrity-recognition-api
- collection_type: open
  name: Amazon Rekognition Celebrity Recognition Content Moderation API
  slug: open-amazon-rekognition-content-moderation-api
- collection_type: open
  name: Amazon Rekognition Celebrity Recognition Custom Labels API
  slug: open-amazon-rekognition-custom-labels-api
- collection_type: open
  name: Amazon Rekognition Celebrity Recognition Face Collections API
  slug: open-amazon-rekognition-face-collections-api
- collection_type: open
  name: Amazon Rekognition Celebrity Recognition Face Liveness API
  slug: open-amazon-rekognition-face-liveness-api
- collection_type: open
  name: Amazon Rekognition Celebrity Recognition Face Search API
  slug: open-amazon-rekognition-face-search-api
- collection_type: open
  name: Amazon Rekognition Celebrity Recognition Facial Analysis API
  slug: open-amazon-rekognition-facial-analysis-api
- collection_type: open
  name: Amazon Rekognition Celebrity Recognition Image Analysis API
  slug: open-amazon-rekognition-image-analysis-api
- collection_type: open
  name: Amazon Rekognition Celebrity Recognition Stored Video Analysis API
  slug: open-amazon-rekognition-stored-video-analysis-api
- collection_type: open
  name: Amazon Rekognition Celebrity Recognition Text Detection API
  slug: open-amazon-rekognition-text-detection-api
- collection_type: open
  name: Amazon Rekognition
  slug: open-amazon-rekognition
common:
- group: agent
  href: https://artifacts.apis.io/amazon-rekognition/llms/amazon-rekognition-api-reference-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amazon-rekognition-api-reference-llms.txt
- group: build
  href: https://artifacts.apis.io/amazon-rekognition/mcp/amazon-rekognition-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/amazon-rekognition-tool-crosswalk.yml
- group: company
  title: ''
  type: Newsroom
  url: https://aws.amazon.com/media/?nc2=h_sol_ind_med
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.aws.amazon.com/rekognition/latest/dg/getting-started.html
- group: docs
  title: ''
  type: APIReference
  url: https://docs.aws.amazon.com/rekognition/latest/APIReference/Welcome.html
- group: other
  title: ''
  type: Resources
  url: https://aws.amazon.com/rekognition/resources/
- group: design
  href: https://artifacts.apis.io/amazon-rekognition/rules/amazon-rekognition-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-rekognition-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-rekognition/rules/amazon-rekognition-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-rekognition-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-rekognition/rules/amazon-rekognition-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-rekognition-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-rekognition/vocabulary/amazon-rekognition-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-rekognition-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/amazon-rekognition/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/amazon-rekognition/conventions/amazon-rekognition-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/amazon-rekognition-conventions.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.aws.amazon.com/rekognition/latest/dg/rekognition-availability-changes.html
- group: other
  href: https://artifacts.apis.io/amazon-rekognition/hosts/amazon-rekognition-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/amazon-rekognition-hosts.yml
- group: other
  href: https://artifacts.apis.io/amazon-rekognition/vendors/amazon-rekognition-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/amazon-rekognition-vendors.yml
- group: build
  href: https://artifacts.apis.io/amazon-rekognition/packages/amazon-rekognition-packages.yml
  title: ''
  type: SDKs
  url: packages/amazon-rekognition-packages.yml
- group: start
  title: ''
  type: SignUp
  url: https://signin.aws.amazon.com/signup?request_type=builderId
- group: operate
  href: https://artifacts.apis.io/amazon-rekognition/rate-limits/amazon-rekognition-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/amazon-rekognition-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-rekognition/finops/amazon-rekognition-finops.yml
  title: ''
  type: FinOps
  url: finops/amazon-rekognition-finops.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-rekognition/plans/amazon-rekognition-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/amazon-rekognition-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://aws.amazon.com/rekognition/
- group: agent
  href: https://artifacts.apis.io/amazon-rekognition/agentic-access/amazon-rekognition-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/amazon-rekognition-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/amazon-rekognition/security/amazon-rekognition-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/amazon-rekognition-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/amazon-rekognition/security/amazon-rekognition-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/amazon-rekognition-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/amazon-rekognition/security/amazon-rekognition-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amazon-rekognition-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/amazon-rekognition/authentication/amazon-rekognition-authentication.yml
  title: ''
  type: Authentication
  url: authentication/amazon-rekognition-authentication.yml
- group: build
  href: https://artifacts.apis.io/amazon-rekognition/packages/amazon-rekognition-packages.yml
  title: ''
  type: Packages
  url: packages/amazon-rekognition-packages.yml
- group: agent
  href: https://artifacts.apis.io/amazon-rekognition/mcp/amazon-rekognition-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/amazon-rekognition-mcp.yml
- group: agent
  href: https://artifacts.apis.io/amazon-rekognition/well-known/amazon-rekognition-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amazon-rekognition-well-known.yml
- group: auth
  href: https://artifacts.apis.io/amazon-rekognition/well-known/amazon-rekognition-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-rekognition-security.txt
- group: agent
  href: https://artifacts.apis.io/amazon-rekognition/llms/amazon-rekognition-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amazon-rekognition-llms.txt
- group: other
  href: https://artifacts.apis.io/amazon-rekognition/overlays/amazon-rekognition-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/amazon-rekognition-openapi-overlay.yaml
- group: design
  href: https://artifacts.apis.io/amazon-rekognition/errors/amazon-rekognition-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/amazon-rekognition-problem-types.yml
- group: design
  href: https://artifacts.apis.io/amazon-rekognition/lifecycle/amazon-rekognition-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/amazon-rekognition-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/amazon-rekognition/conformance/amazon-rekognition-conformance.yml
  title: ''
  type: Conformance
  url: conformance/amazon-rekognition-conformance.yml
- group: design
  href: https://artifacts.apis.io/amazon-rekognition/conventions/amazon-rekognition-conventions.yml
  title: ''
  type: Conventions
  url: conventions/amazon-rekognition-conventions.yml
- group: operate
  href: https://artifacts.apis.io/amazon-rekognition/changelog/amazon-rekognition-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/amazon-rekognition-changelog.yml
- group: build
  href: https://artifacts.apis.io/amazon-rekognition/cli/amazon-rekognition-cli.yml
  title: ''
  type: CLI
  url: cli/amazon-rekognition-cli.yml
- group: design
  href: https://artifacts.apis.io/amazon-rekognition/components/amazon-rekognition-components.yml
  title: ''
  type: Components
  url: components/amazon-rekognition-components.yml
- group: design
  href: https://artifacts.apis.io/amazon-rekognition/data-model/amazon-rekognition-data-model.yml
  title: ''
  type: DataModel
  url: data-model/amazon-rekognition-data-model.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/amazon-rekognition/overview
- group: design
  href: https://artifacts.apis.io/amazon-rekognition/arazzo/amazon-rekognition-celebrity-scene-context-workflow.yml
  title: Amazon Rekognition Celebrity Scene Context
  type: Arazzo
  url: arazzo/amazon-rekognition-celebrity-scene-context-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-rekognition/arazzo/amazon-rekognition-custom-labels-and-moderate-workflow.yml
  title: Amazon Rekognition Custom Labels and Moderate
  type: Arazzo
  url: arazzo/amazon-rekognition-custom-labels-and-moderate-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-rekognition/arazzo/amazon-rekognition-detect-then-compare-faces-workflow.yml
  title: Amazon Rekognition Detect then Compare Faces
  type: Arazzo
  url: arazzo/amazon-rekognition-detect-then-compare-faces-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-rekognition/arazzo/amazon-rekognition-enroll-and-search-face-workflow.yml
  title: Amazon Rekognition Enroll and Search a Face
  type: Arazzo
  url: arazzo/amazon-rekognition-enroll-and-search-face-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-rekognition/arazzo/amazon-rekognition-face-liveness-session-workflow.yml
  title: Amazon Rekognition Face Liveness Session
  type: Arazzo
  url: arazzo/amazon-rekognition-face-liveness-session-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-rekognition/arazzo/amazon-rekognition-label-and-moderate-image-workflow.yml
  title: Amazon Rekognition Label and Moderate an Image
  type: Arazzo
  url: arazzo/amazon-rekognition-label-and-moderate-image-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-rekognition/arazzo/amazon-rekognition-quality-gated-enrollment-workflow.yml
  title: Amazon Rekognition Quality Gated Enrollment
  type: Arazzo
  url: arazzo/amazon-rekognition-quality-gated-enrollment-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-rekognition/arazzo/amazon-rekognition-reuse-or-create-collection-enroll-workflow.yml
  title: Amazon Rekognition Reuse or Create Collection then Enroll
  type: Arazzo
  url: arazzo/amazon-rekognition-reuse-or-create-collection-enroll-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-rekognition/arazzo/amazon-rekognition-text-and-moderation-screen-workflow.yml
  title: Amazon Rekognition Text and Moderation Screen
  type: Arazzo
  url: arazzo/amazon-rekognition-text-and-moderation-screen-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-rekognition/arazzo/amazon-rekognition-verify-face-against-collection-workflow.yml
  title: Amazon Rekognition Verify a Face Against a Collection
  type: Arazzo
  url: arazzo/amazon-rekognition-verify-face-against-collection-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-rekognition/arazzo/amazon-rekognition-video-label-detection-job-workflow.yml
  title: Amazon Rekognition Video Label Detection Job
  type: Arazzo
  url: arazzo/amazon-rekognition-video-label-detection-job-workflow.yml
- group: start
  title: ''
  type: Portal
  url: https://aws.amazon.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://aws.amazon.com/rekognition/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aws.amazon.com/rekognition/
- group: start
  title: ''
  type: Console
  url: https://console.aws.amazon.com/rekognition/
- group: start
  title: ''
  type: Signup
  url: https://portal.aws.amazon.com/billing/signup
- group: commercial
  title: ''
  type: Pricing
  url: https://aws.amazon.com/rekognition/pricing/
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
- group: operate
  title: ''
  type: FAQ
  url: https://aws.amazon.com/rekognition/faqs/
- group: company
  title: ''
  type: Blog
  url: https://aws.amazon.com/blogs/machine-learning/category/artificial-intelligence/amazon-rekognition/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aws
- group: operate
  title: ''
  type: StatusPage
  url: https://health.aws.amazon.com/health/status
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/user/AmazonWebServices
- group: operate
  title: ''
  type: StackOverflow
  url: https://stackoverflow.com/questions/tagged/amazon-rekognition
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
- group: other
  title: ''
  type: KnowledgeCenter
  url: https://repost.aws/knowledge-center
- group: design
  href: https://artifacts.apis.io/amazon-rekognition/rules/amazon-rekognition-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/amazon-rekognition-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-rekognition/vocabulary/amazon-rekognition-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-rekognition-vocabulary.yaml
- group: design
  href: https://artifacts.apis.io/amazon-rekognition/json-ld/amazon-rekognition-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/amazon-rekognition-context.jsonld
- group: docs
  href: https://artifacts.apis.io/amazon-rekognition/json-schema/amazon-rekognition-bounding-box-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-rekognition-bounding-box-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-rekognition/json-schema/amazon-rekognition-compare-faces-request-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-rekognition-compare-faces-request-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-rekognition/json-schema/amazon-rekognition-compare-faces-response-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-rekognition-compare-faces-response-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-rekognition/json-schema/amazon-rekognition-create-collection-request-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-rekognition-create-collection-request-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-rekognition/json-schema/amazon-rekognition-create-collection-response-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-rekognition-create-collection-response-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-rekognition/json-schema/amazon-rekognition-create-face-liveness-session-request-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-rekognition-create-face-liveness-session-request-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-rekognition/json-schema/amazon-rekognition-create-face-liveness-session-response-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-rekognition-create-face-liveness-session-response-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-rekognition/json-schema/amazon-rekognition-detect-custom-labels-request-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-rekognition-detect-custom-labels-request-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-rekognition/json-schema/amazon-rekognition-detect-custom-labels-response-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-rekognition-detect-custom-labels-response-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-rekognition/json-schema/amazon-rekognition-detect-faces-request-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-rekognition-detect-faces-request-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-rekognition/json-schema/amazon-rekognition-detect-faces-response-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-rekognition-detect-faces-response-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-rekognition/json-schema/amazon-rekognition-detect-labels-request-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-rekognition-detect-labels-request-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-rekognition/json-schema/amazon-rekognition-detect-labels-response-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-rekognition-detect-labels-response-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-rekognition/json-schema/amazon-rekognition-detect-moderation-labels-request-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-rekognition-detect-moderation-labels-request-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-rekognition/json-schema/amazon-rekognition-detect-moderation-labels-response-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-rekognition-detect-moderation-labels-response-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-rekognition/json-schema/amazon-rekognition-detect-text-response-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-rekognition-detect-text-response-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-rekognition/json-schema/amazon-rekognition-detectlabelsresponse-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-rekognition-detectlabelsresponse-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-rekognition/json-schema/amazon-rekognition-face-detail-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-rekognition-face-detail-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-rekognition/json-schema/amazon-rekognition-get-face-liveness-session-results-request-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-rekognition-get-face-liveness-session-results-request-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-rekognition/json-schema/amazon-rekognition-get-face-liveness-session-results-response-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-rekognition-get-face-liveness-session-results-response-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-rekognition/json-schema/amazon-rekognition-get-label-detection-response-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-rekognition-get-label-detection-response-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-rekognition/json-schema/amazon-rekognition-get-video-job-result-request-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-rekognition-get-video-job-result-request-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-rekognition/json-schema/amazon-rekognition-image-only-request-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-rekognition-image-only-request-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-rekognition/json-schema/amazon-rekognition-image-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-rekognition-image-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-rekognition/json-schema/amazon-rekognition-index-faces-request-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-rekognition-index-faces-request-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-rekognition/json-schema/amazon-rekognition-index-faces-response-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-rekognition-index-faces-response-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-rekognition/json-schema/amazon-rekognition-label-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-rekognition-label-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-rekognition/json-schema/amazon-rekognition-list-collections-response-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-rekognition-list-collections-response-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-rekognition/json-schema/amazon-rekognition-notification-channel-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-rekognition-notification-channel-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-rekognition/json-schema/amazon-rekognition-recognize-celebrities-response-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-rekognition-recognize-celebrities-response-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-rekognition/json-schema/amazon-rekognition-s3-object-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-rekognition-s3-object-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-rekognition/json-schema/amazon-rekognition-search-faces-by-image-request-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-rekognition-search-faces-by-image-request-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-rekognition/json-schema/amazon-rekognition-search-faces-by-image-response-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-rekognition-search-faces-by-image-response-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-rekognition/json-schema/amazon-rekognition-start-label-detection-request-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-rekognition-start-label-detection-request-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-rekognition/json-schema/amazon-rekognition-start-video-job-response-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-rekognition-start-video-job-response-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-rekognition/json-schema/amazon-rekognition-video-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-rekognition-video-schema.json
- group: design
  href: https://artifacts.apis.io/amazon-rekognition/json-structure/amazon-rekognition-bounding-box-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-rekognition-bounding-box-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-rekognition/json-structure/amazon-rekognition-compare-faces-request-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-rekognition-compare-faces-request-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-rekognition/json-structure/amazon-rekognition-compare-faces-response-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-rekognition-compare-faces-response-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-rekognition/json-structure/amazon-rekognition-create-collection-request-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-rekognition-create-collection-request-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-rekognition/json-structure/amazon-rekognition-create-collection-response-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-rekognition-create-collection-response-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-rekognition/json-structure/amazon-rekognition-create-face-liveness-session-request-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-rekognition-create-face-liveness-session-request-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-rekognition/json-structure/amazon-rekognition-create-face-liveness-session-response-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-rekognition-create-face-liveness-session-response-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-rekognition/json-structure/amazon-rekognition-detect-custom-labels-request-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-rekognition-detect-custom-labels-request-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-rekognition/json-structure/amazon-rekognition-detect-custom-labels-response-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-rekognition-detect-custom-labels-response-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-rekognition/json-structure/amazon-rekognition-detect-faces-request-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-rekognition-detect-faces-request-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-rekognition/json-structure/amazon-rekognition-detect-faces-response-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-rekognition-detect-faces-response-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-rekognition/json-structure/amazon-rekognition-detect-labels-request-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-rekognition-detect-labels-request-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-rekognition/json-structure/amazon-rekognition-detect-labels-response-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-rekognition-detect-labels-response-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-rekognition/json-structure/amazon-rekognition-detect-moderation-labels-request-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-rekognition-detect-moderation-labels-request-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-rekognition/json-structure/amazon-rekognition-detect-moderation-labels-response-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-rekognition-detect-moderation-labels-response-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-rekognition/json-structure/amazon-rekognition-detect-text-response-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-rekognition-detect-text-response-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-rekognition/json-structure/amazon-rekognition-detectlabelsresponse-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-rekognition-detectlabelsresponse-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-rekognition/json-structure/amazon-rekognition-face-detail-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-rekognition-face-detail-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-rekognition/json-structure/amazon-rekognition-get-face-liveness-session-results-request-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-rekognition-get-face-liveness-session-results-request-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-rekognition/json-structure/amazon-rekognition-get-face-liveness-session-results-response-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-rekognition-get-face-liveness-session-results-response-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-rekognition/json-structure/amazon-rekognition-get-label-detection-response-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-rekognition-get-label-detection-response-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-rekognition/json-structure/amazon-rekognition-get-video-job-result-request-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-rekognition-get-video-job-result-request-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-rekognition/json-structure/amazon-rekognition-image-only-request-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-rekognition-image-only-request-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-rekognition/json-structure/amazon-rekognition-image-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-rekognition-image-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-rekognition/json-structure/amazon-rekognition-index-faces-request-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-rekognition-index-faces-request-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-rekognition/json-structure/amazon-rekognition-index-faces-response-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-rekognition-index-faces-response-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-rekognition/json-structure/amazon-rekognition-label-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-rekognition-label-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-rekognition/json-structure/amazon-rekognition-list-collections-response-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-rekognition-list-collections-response-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-rekognition/json-structure/amazon-rekognition-notification-channel-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-rekognition-notification-channel-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-rekognition/json-structure/amazon-rekognition-recognize-celebrities-response-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-rekognition-recognize-celebrities-response-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-rekognition/json-structure/amazon-rekognition-s3-object-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-rekognition-s3-object-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-rekognition/json-structure/amazon-rekognition-search-faces-by-image-request-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-rekognition-search-faces-by-image-request-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-rekognition/json-structure/amazon-rekognition-search-faces-by-image-response-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-rekognition-search-faces-by-image-response-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-rekognition/json-structure/amazon-rekognition-start-label-detection-request-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-rekognition-start-label-detection-request-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-rekognition/json-structure/amazon-rekognition-start-video-job-response-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-rekognition-start-video-job-response-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-rekognition/json-structure/amazon-rekognition-video-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-rekognition-video-structure.json
- group: build
  href: https://artifacts.apis.io/amazon-rekognition/examples/amazon-rekognition-bounding-box-example.json
  title: ''
  type: Examples
  url: examples/amazon-rekognition-bounding-box-example.json
- group: build
  href: https://artifacts.apis.io/amazon-rekognition/examples/amazon-rekognition-compare-faces-request-example.json
  title: ''
  type: Examples
  url: examples/amazon-rekognition-compare-faces-request-example.json
- group: build
  href: https://artifacts.apis.io/amazon-rekognition/examples/amazon-rekognition-compare-faces-response-example.json
  title: ''
  type: Examples
  url: examples/amazon-rekognition-compare-faces-response-example.json
- group: build
  href: https://artifacts.apis.io/amazon-rekognition/examples/amazon-rekognition-create-collection-request-example.json
  title: ''
  type: Examples
  url: examples/amazon-rekognition-create-collection-request-example.json
- group: build
  href: https://artifacts.apis.io/amazon-rekognition/examples/amazon-rekognition-create-collection-response-example.json
  title: ''
  type: Examples
  url: examples/amazon-rekognition-create-collection-response-example.json
- group: build
  href: https://artifacts.apis.io/amazon-rekognition/examples/amazon-rekognition-create-face-liveness-session-request-example.json
  title: ''
  type: Examples
  url: examples/amazon-rekognition-create-face-liveness-session-request-example.json
- group: build
  href: https://artifacts.apis.io/amazon-rekognition/examples/amazon-rekognition-create-face-liveness-session-response-example.json
  title: ''
  type: Examples
  url: examples/amazon-rekognition-create-face-liveness-session-response-example.json
- group: build
  href: https://artifacts.apis.io/amazon-rekognition/examples/amazon-rekognition-detect-custom-labels-request-example.json
  title: ''
  type: Examples
  url: examples/amazon-rekognition-detect-custom-labels-request-example.json
- group: build
  href: https://artifacts.apis.io/amazon-rekognition/examples/amazon-rekognition-detect-custom-labels-response-example.json
  title: ''
  type: Examples
  url: examples/amazon-rekognition-detect-custom-labels-response-example.json
- group: build
  href: https://artifacts.apis.io/amazon-rekognition/examples/amazon-rekognition-detect-faces-request-example.json
  title: ''
  type: Examples
  url: examples/amazon-rekognition-detect-faces-request-example.json
- group: build
  href: https://artifacts.apis.io/amazon-rekognition/examples/amazon-rekognition-detect-faces-response-example.json
  title: ''
  type: Examples
  url: examples/amazon-rekognition-detect-faces-response-example.json
- group: build
  href: https://artifacts.apis.io/amazon-rekognition/examples/amazon-rekognition-detect-labels-request-example.json
  title: ''
  type: Examples
  url: examples/amazon-rekognition-detect-labels-request-example.json
- group: build
  href: https://artifacts.apis.io/amazon-rekognition/examples/amazon-rekognition-detect-labels-response-example.json
  title: ''
  type: Examples
  url: examples/amazon-rekognition-detect-labels-response-example.json
- group: build
  href: https://artifacts.apis.io/amazon-rekognition/examples/amazon-rekognition-detect-moderation-labels-request-example.json
  title: ''
  type: Examples
  url: examples/amazon-rekognition-detect-moderation-labels-request-example.json
- group: build
  href: https://artifacts.apis.io/amazon-rekognition/examples/amazon-rekognition-detect-moderation-labels-response-example.json
  title: ''
  type: Examples
  url: examples/amazon-rekognition-detect-moderation-labels-response-example.json
- group: build
  href: https://artifacts.apis.io/amazon-rekognition/examples/amazon-rekognition-detect-text-response-example.json
  title: ''
  type: Examples
  url: examples/amazon-rekognition-detect-text-response-example.json
- group: build
  href: https://artifacts.apis.io/amazon-rekognition/examples/amazon-rekognition-detectlabelsresponse-example.json
  title: ''
  type: Examples
  url: examples/amazon-rekognition-detectlabelsresponse-example.json
- group: build
  href: https://artifacts.apis.io/amazon-rekognition/examples/amazon-rekognition-face-detail-example.json
  title: ''
  type: Examples
  url: examples/amazon-rekognition-face-detail-example.json
- group: build
  href: https://artifacts.apis.io/amazon-rekognition/examples/amazon-rekognition-get-face-liveness-session-results-request-example.json
  title: ''
  type: Examples
  url: examples/amazon-rekognition-get-face-liveness-session-results-request-example.json
- group: build
  href: https://artifacts.apis.io/amazon-rekognition/examples/amazon-rekognition-get-face-liveness-session-results-response-example.json
  title: ''
  type: Examples
  url: examples/amazon-rekognition-get-face-liveness-session-results-response-example.json
- group: build
  href: https://artifacts.apis.io/amazon-rekognition/examples/amazon-rekognition-get-label-detection-response-example.json
  title: ''
  type: Examples
  url: examples/amazon-rekognition-get-label-detection-response-example.json
- group: build
  href: https://artifacts.apis.io/amazon-rekognition/examples/amazon-rekognition-get-video-job-result-request-example.json
  title: ''
  type: Examples
  url: examples/amazon-rekognition-get-video-job-result-request-example.json
- group: build
  href: https://artifacts.apis.io/amazon-rekognition/examples/amazon-rekognition-image-example.json
  title: ''
  type: Examples
  url: examples/amazon-rekognition-image-example.json
- group: build
  href: https://artifacts.apis.io/amazon-rekognition/examples/amazon-rekognition-image-only-request-example.json
  title: ''
  type: Examples
  url: examples/amazon-rekognition-image-only-request-example.json
- group: build
  href: https://artifacts.apis.io/amazon-rekognition/examples/amazon-rekognition-index-faces-request-example.json
  title: ''
  type: Examples
  url: examples/amazon-rekognition-index-faces-request-example.json
- group: build
  href: https://artifacts.apis.io/amazon-rekognition/examples/amazon-rekognition-index-faces-response-example.json
  title: ''
  type: Examples
  url: examples/amazon-rekognition-index-faces-response-example.json
- group: build
  href: https://artifacts.apis.io/amazon-rekognition/examples/amazon-rekognition-label-example.json
  title: ''
  type: Examples
  url: examples/amazon-rekognition-label-example.json
- group: build
  href: https://artifacts.apis.io/amazon-rekognition/examples/amazon-rekognition-list-collections-response-example.json
  title: ''
  type: Examples
  url: examples/amazon-rekognition-list-collections-response-example.json
- group: build
  href: https://artifacts.apis.io/amazon-rekognition/examples/amazon-rekognition-notification-channel-example.json
  title: ''
  type: Examples
  url: examples/amazon-rekognition-notification-channel-example.json
- group: build
  href: https://artifacts.apis.io/amazon-rekognition/examples/amazon-rekognition-recognize-celebrities-response-example.json
  title: ''
  type: Examples
  url: examples/amazon-rekognition-recognize-celebrities-response-example.json
- group: build
  href: https://artifacts.apis.io/amazon-rekognition/examples/amazon-rekognition-s3-object-example.json
  title: ''
  type: Examples
  url: examples/amazon-rekognition-s3-object-example.json
- group: build
  href: https://artifacts.apis.io/amazon-rekognition/examples/amazon-rekognition-search-faces-by-image-request-example.json
  title: ''
  type: Examples
  url: examples/amazon-rekognition-search-faces-by-image-request-example.json
- group: build
  href: https://artifacts.apis.io/amazon-rekognition/examples/amazon-rekognition-search-faces-by-image-response-example.json
  title: ''
  type: Examples
  url: examples/amazon-rekognition-search-faces-by-image-response-example.json
- group: build
  href: https://artifacts.apis.io/amazon-rekognition/examples/amazon-rekognition-start-label-detection-request-example.json
  title: ''
  type: Examples
  url: examples/amazon-rekognition-start-label-detection-request-example.json
- group: build
  href: https://artifacts.apis.io/amazon-rekognition/examples/amazon-rekognition-start-video-job-response-example.json
  title: ''
  type: Examples
  url: examples/amazon-rekognition-start-video-job-response-example.json
- group: build
  href: https://artifacts.apis.io/amazon-rekognition/examples/amazon-rekognition-video-example.json
  title: ''
  type: Examples
  url: examples/amazon-rekognition-video-example.json
- group: build
  title: ''
  type: Integrations
  url: https://aws.amazon.com/partners/
- group: commercial
  href: https://artifacts.apis.io/amazon-rekognition/terms/amazon-rekognition-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/amazon-rekognition-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/amazon-rekognition/privacy/amazon-rekognition-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/amazon-rekognition-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/amazon-rekognition/compliance/amazon-rekognition-compliance.yml
  title: ''
  type: Attestations
  url: compliance/amazon-rekognition-compliance.yml
- group: other
  href: https://artifacts.apis.io/amazon-rekognition/eligibility/amazon-rekognition-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/amazon-rekognition-eligibility.yml
created: '2024-01-15'
description: Amazon Rekognition is a cloud-based computer vision service that makes it easy to add image and video analysis to your applications, providing capabilities such as object and scene detection, facial analysis, face comparison, celebrity recognition, text detection, content moderation, custom labels, face liveness detection, and streaming video analysis using deep learning technology.
examples:
- key_count: 4
  name: Amazon Rekognition Bounding Box Example
  slug: amazon-rekognition-bounding-box-example
- key_count: 4
  name: Amazon Rekognition Compare Faces Request Example
  slug: amazon-rekognition-compare-faces-request-example
- key_count: 3
  name: Amazon Rekognition Compare Faces Response Example
  slug: amazon-rekognition-compare-faces-response-example
- key_count: 2
  name: Amazon Rekognition Create Collection Request Example
  slug: amazon-rekognition-create-collection-request-example
- key_count: 3
  name: Amazon Rekognition Create Collection Response Example
  slug: amazon-rekognition-create-collection-response-example
- key_count: 3
  name: Amazon Rekognition Create Face Liveness Session Request Example
  slug: amazon-rekognition-create-face-liveness-session-request-example
- key_count: 1
  name: Amazon Rekognition Create Face Liveness Session Response Example
  slug: amazon-rekognition-create-face-liveness-session-response-example
- key_count: 4
  name: Amazon Rekognition Detect Custom Labels Request Example
  slug: amazon-rekognition-detect-custom-labels-request-example
- key_count: 1
  name: Amazon Rekognition Detect Custom Labels Response Example
  slug: amazon-rekognition-detect-custom-labels-response-example
- key_count: 2
  name: Amazon Rekognition Detect Faces Request Example
  slug: amazon-rekognition-detect-faces-request-example
- key_count: 2
  name: Amazon Rekognition Detect Faces Response Example
  slug: amazon-rekognition-detect-faces-response-example
- key_count: 5
  name: Amazon Rekognition Detect Labels Request Example
  slug: amazon-rekognition-detect-labels-request-example
- key_count: 4
  name: Amazon Rekognition Detect Labels Response Example
  slug: amazon-rekognition-detect-labels-response-example
- key_count: 4
  name: Amazon Rekognition Detect Moderation Labels Request Example
  slug: amazon-rekognition-detect-moderation-labels-request-example
- key_count: 4
  name: Amazon Rekognition Detect Moderation Labels Response Example
  slug: amazon-rekognition-detect-moderation-labels-response-example
- key_count: 2
  name: Amazon Rekognition Detect Text Response Example
  slug: amazon-rekognition-detect-text-response-example
- key_count: 3
  name: Amazon Rekognition Detectlabelsresponse Example
  slug: amazon-rekognition-detectlabelsresponse-example
- key_count: 6
  name: Amazon Rekognition Face Detail Example
  slug: amazon-rekognition-face-detail-example
- key_count: 1
  name: Amazon Rekognition Get Face Liveness Session Results Request Example
  slug: amazon-rekognition-get-face-liveness-session-results-request-example
- key_count: 5
  name: Amazon Rekognition Get Face Liveness Session Results Response Example
  slug: amazon-rekognition-get-face-liveness-session-results-response-example
- key_count: 7
  name: Amazon Rekognition Get Label Detection Response Example
  slug: amazon-rekognition-get-label-detection-response-example
- key_count: 5
  name: Amazon Rekognition Get Video Job Result Request Example
  slug: amazon-rekognition-get-video-job-result-request-example
- key_count: 2
  name: Amazon Rekognition Image Example
  slug: amazon-rekognition-image-example
- key_count: 1
  name: Amazon Rekognition Image Only Request Example
  slug: amazon-rekognition-image-only-request-example
- key_count: 6
  name: Amazon Rekognition Index Faces Request Example
  slug: amazon-rekognition-index-faces-request-example
- key_count: 4
  name: Amazon Rekognition Index Faces Response Example
  slug: amazon-rekognition-index-faces-response-example
- key_count: 4
  name: Amazon Rekognition Label Example
  slug: amazon-rekognition-label-example
- key_count: 3
  name: Amazon Rekognition List Collections Response Example
  slug: amazon-rekognition-list-collections-response-example
- key_count: 2
  name: Amazon Rekognition Notification Channel Example
  slug: amazon-rekognition-notification-channel-example
- key_count: 2
  name: Amazon Rekognition Recognize Celebrities Response Example
  slug: amazon-rekognition-recognize-celebrities-response-example
- key_count: 3
  name: Amazon Rekognition S3 Object Example
  slug: amazon-rekognition-s3-object-example
- key_count: 5
  name: Amazon Rekognition Search Faces By Image Request Example
  slug: amazon-rekognition-search-faces-by-image-request-example
- key_count: 4
  name: Amazon Rekognition Search Faces By Image Response Example
  slug: amazon-rekognition-search-faces-by-image-response-example
- key_count: 7
  name: Amazon Rekognition Start Label Detection Request Example
  slug: amazon-rekognition-start-label-detection-request-example
- key_count: 1
  name: Amazon Rekognition Start Video Job Response Example
  slug: amazon-rekognition-start-video-job-response-example
- key_count: 1
  name: Amazon Rekognition Video Example
  slug: amazon-rekognition-video-example
features:
- description: Detect thousands of objects, scenes, and concepts in images and videos with high confidence scores using deep learning.
  name: Object and Scene Detection
- description: Detect and analyze faces with attributes including age range, emotions, gender, and facial landmarks.
  name: Facial Analysis
- description: Compare faces across images to determine if they are the same person with a similarity score.
  name: Face Comparison
- description: Create searchable face collections to index and search millions of faces in near real-time.
  name: Face Collections
- description: Identify thousands of celebrities in images and videos across categories like sports, entertainment, and politics.
  name: Celebrity Recognition
- description: Detect and extract printed and handwritten text from images and videos in multiple languages.
  name: Text Detection
- description: Detect explicit, inappropriate, or violent content in images and videos for automated content moderation.
  name: Content Moderation
- description: Build and train custom image classifiers using your own labeled images for domain-specific object detection.
  name: Custom Labels
- description: Detect personal protective equipment such as face covers, hand covers, and head covers on persons in images.
  name: Protective Equipment Detection
- description: Verify that a user is physically present during identity verification to prevent spoofing attacks.
  name: Face Liveness Detection
- description: Track and follow identified people across frames in stored video footage.
  name: People Pathing
- description: Identify technical cues and segments such as black frames, end credits, and color bars in video content.
  name: Video Segmentation
- description: Analyze live streaming video in real-time using Amazon Kinesis Video Streams integration.
  name: Streaming Video Analysis
- description: Evaluate image quality attributes including sharpness, brightness, contrast, and dominant colors.
  name: Image Properties Analysis
finops:
- has_sources: true
  method: derived
  name: Amazon Rekognition Finops
  primary_unit: image
  service_category: ''
  slug: amazon-rekognition-finops
  template: false
image: https://a0.awsstatic.com/libra-css/images/logos/aws_logo_smile_1200x630.png
integrations:
- description: Process images and videos stored in Amazon S3 buckets directly without downloading content.
  name: Amazon S3
- description: Analyze live video streams in real-time by integrating with Kinesis Video Streams for streaming analysis.
  name: Amazon Kinesis Video Streams
- description: Trigger serverless analysis pipelines by invoking Rekognition from Lambda functions in event-driven architectures.
  name: AWS Lambda
- description: Receive asynchronous notifications when stored video analysis jobs complete via Amazon SNS.
  name: Amazon SNS
- description: Control access to Rekognition APIs using AWS Identity and Access Management policies and roles.
  name: AWS IAM
- description: Monitor Rekognition API usage, latency, and error metrics through CloudWatch dashboards and alarms.
  name: Amazon CloudWatch
- description: Orchestrate multi-step computer vision workflows using Step Functions to chain Rekognition operations.
  name: AWS Step Functions
- description: Route low-confidence Rekognition predictions to human reviewers using Amazon Augmented AI for quality control.
  name: Amazon Augmented AI (A2I)
json_schemas:
- name: AssociateFacesRequest
  property_count: 5
  slug: amazon-rekognition-associate-faces-request
- name: AssociateFacesResponse
  property_count: 3
  slug: amazon-rekognition-associate-faces-response
- name: BoundingBox
  property_count: 4
  slug: amazon-rekognition-bounding-box
- name: CompareFacesRequest
  property_count: 4
  slug: amazon-rekognition-compare-faces-request
- name: CompareFacesResponse
  property_count: 3
  slug: amazon-rekognition-compare-faces-response
- name: CopyProjectVersionRequest
  property_count: 7
  slug: amazon-rekognition-copy-project-version-request
- name: CreateCollectionRequest
  property_count: 2
  slug: amazon-rekognition-create-collection-request
- name: CreateCollectionResponse
  property_count: 3
  slug: amazon-rekognition-create-collection-response
- name: CreateDatasetRequest
  property_count: 4
  slug: amazon-rekognition-create-dataset-request
- name: CreateDatasetResponse
  property_count: 1
  slug: amazon-rekognition-create-dataset-response
- name: CreateFaceLivenessSessionRequest
  property_count: 3
  slug: amazon-rekognition-create-face-liveness-session-request
- name: CreateFaceLivenessSessionResponse
  property_count: 1
  slug: amazon-rekognition-create-face-liveness-session-response
- name: CreateProjectVersionRequest
  property_count: 9
  slug: amazon-rekognition-create-project-version-request
- name: CreateStreamProcessorRequest
  property_count: 10
  slug: amazon-rekognition-create-stream-processor-request
- name: CreateUserRequest
  property_count: 3
  slug: amazon-rekognition-create-user-request
- name: DeleteDatasetRequest
  property_count: 1
  slug: amazon-rekognition-delete-dataset-request
- name: DeleteDatasetResponse
  property_count: 0
  slug: amazon-rekognition-delete-dataset-response
- name: DeleteProjectPolicyRequest
  property_count: 3
  slug: amazon-rekognition-delete-project-policy-request
- name: DeleteProjectPolicyResponse
  property_count: 0
  slug: amazon-rekognition-delete-project-policy-response
- name: DeleteUserRequest
  property_count: 3
  slug: amazon-rekognition-delete-user-request
- name: DescribeDatasetRequest
  property_count: 1
  slug: amazon-rekognition-describe-dataset-request
- name: DescribeDatasetResponse
  property_count: 1
  slug: amazon-rekognition-describe-dataset-response
- name: DescribeProjectVersionsRequest
  property_count: 4
  slug: amazon-rekognition-describe-project-versions-request
- name: DescribeProjectVersionsResponse
  property_count: 2
  slug: amazon-rekognition-describe-project-versions-response
- name: DescribeProjectsRequest
  property_count: 4
  slug: amazon-rekognition-describe-projects-request
- name: DescribeStreamProcessorResponse
  property_count: 14
  slug: amazon-rekognition-describe-stream-processor-response
- name: DetectCustomLabelsRequest
  property_count: 4
  slug: amazon-rekognition-detect-custom-labels-request
- name: DetectCustomLabelsResponse
  property_count: 1
  slug: amazon-rekognition-detect-custom-labels-response
- name: DetectFacesRequest
  property_count: 2
  slug: amazon-rekognition-detect-faces-request
- name: DetectFacesResponse
  property_count: 2
  slug: amazon-rekognition-detect-faces-response
- name: DetectLabelsRequest
  property_count: 5
  slug: amazon-rekognition-detect-labels-request
- name: DetectLabelsResponse
  property_count: 4
  slug: amazon-rekognition-detect-labels-response
- name: DetectModerationLabelsRequest
  property_count: 4
  slug: amazon-rekognition-detect-moderation-labels-request
- name: DetectModerationLabelsResponse
  property_count: 4
  slug: amazon-rekognition-detect-moderation-labels-response
- name: DetectTextResponse
  property_count: 2
  slug: amazon-rekognition-detect-text-response
- name: DetectLabelsResponse
  property_count: 3
  slug: amazon-rekognition-detectlabelsresponse
- name: DisassociateFacesRequest
  property_count: 4
  slug: amazon-rekognition-disassociate-faces-request
- name: DisassociateFacesResponse
  property_count: 3
  slug: amazon-rekognition-disassociate-faces-response
- name: FaceDetail
  property_count: 6
  slug: amazon-rekognition-face-detail
- name: GetCelebrityRecognitionRequest
  property_count: 4
  slug: amazon-rekognition-get-celebrity-recognition-request
- name: GetCelebrityRecognitionResponse
  property_count: 8
  slug: amazon-rekognition-get-celebrity-recognition-response
- name: GetContentModerationRequest
  property_count: 5
  slug: amazon-rekognition-get-content-moderation-request
- name: GetContentModerationResponse
  property_count: 10
  slug: amazon-rekognition-get-content-moderation-response
- name: GetFaceLivenessSessionResultsRequest
  property_count: 1
  slug: amazon-rekognition-get-face-liveness-session-results-request
- name: GetFaceLivenessSessionResultsResponse
  property_count: 5
  slug: amazon-rekognition-get-face-liveness-session-results-response
- name: GetFaceSearchRequest
  property_count: 4
  slug: amazon-rekognition-get-face-search-request
- name: GetFaceSearchResponse
  property_count: 8
  slug: amazon-rekognition-get-face-search-response
- name: GetLabelDetectionRequest
  property_count: 5
  slug: amazon-rekognition-get-label-detection-request
- name: GetLabelDetectionResponse
  property_count: 7
  slug: amazon-rekognition-get-label-detection-response
- name: GetMediaAnalysisJobRequest
  property_count: 1
  slug: amazon-rekognition-get-media-analysis-job-request
- name: GetMediaAnalysisJobResponse
  property_count: 12
  slug: amazon-rekognition-get-media-analysis-job-response
- name: GetSegmentDetectionResponse
  property_count: 10
  slug: amazon-rekognition-get-segment-detection-response
- name: GetTextDetectionRequest
  property_count: 3
  slug: amazon-rekognition-get-text-detection-request
- name: GetTextDetectionResponse
  property_count: 9
  slug: amazon-rekognition-get-text-detection-response
- name: GetVideoJobResultRequest
  property_count: 5
  slug: amazon-rekognition-get-video-job-result-request
- name: ImageOnlyRequest
  property_count: 1
  slug: amazon-rekognition-image-only-request
- name: Image
  property_count: 2
  slug: amazon-rekognition-image
- name: IndexFacesRequest
  property_count: 6
  slug: amazon-rekognition-index-faces-request
- name: IndexFacesResponse
  property_count: 4
  slug: amazon-rekognition-index-faces-response
- name: Label
  property_count: 4
  slug: amazon-rekognition-label
- name: ListCollectionsRequest
  property_count: 2
  slug: amazon-rekognition-list-collections-request
- name: ListCollectionsResponse
  property_count: 3
  slug: amazon-rekognition-list-collections-response
- name: ListDatasetEntriesRequest
  property_count: 7
  slug: amazon-rekognition-list-dataset-entries-request
- name: ListFacesRequest
  property_count: 5
  slug: amazon-rekognition-list-faces-request
- name: ListMediaAnalysisJobsRequest
  property_count: 2
  slug: amazon-rekognition-list-media-analysis-jobs-request
- name: ListMediaAnalysisJobsResponse
  property_count: 2
  slug: amazon-rekognition-list-media-analysis-jobs-response
- name: ListProjectPoliciesRequest
  property_count: 3
  slug: amazon-rekognition-list-project-policies-request
- name: ListProjectPoliciesResponse
  property_count: 2
  slug: amazon-rekognition-list-project-policies-response
- name: ListStreamProcessorsRequest
  property_count: 2
  slug: amazon-rekognition-list-stream-processors-request
- name: ListStreamProcessorsResponse
  property_count: 2
  slug: amazon-rekognition-list-stream-processors-response
- name: LivenessRequestStream
  property_count: 2
  slug: amazon-rekognition-liveness-request-stream
- name: NotificationChannel
  property_count: 2
  slug: amazon-rekognition-notification-channel
- name: PutProjectPolicyRequest
  property_count: 4
  slug: amazon-rekognition-put-project-policy-request
- name: PutProjectPolicyResponse
  property_count: 1
  slug: amazon-rekognition-put-project-policy-response
- name: RecognizeCelebritiesResponse
  property_count: 2
  slug: amazon-rekognition-recognize-celebrities-response
- name: S3Object
  property_count: 3
  slug: amazon-rekognition-s3-object
- name: SearchFacesByImageRequest
  property_count: 5
  slug: amazon-rekognition-search-faces-by-image-request
- name: SearchFacesByImageResponse
  property_count: 4
  slug: amazon-rekognition-search-faces-by-image-response
- name: SearchUsersByImageRequest
  property_count: 5
  slug: amazon-rekognition-search-users-by-image-request
- name: SearchUsersByImageResponse
  property_count: 4
  slug: amazon-rekognition-search-users-by-image-response
- name: SearchUsersRequest
  property_count: 5
  slug: amazon-rekognition-search-users-request
- name: SearchUsersResponse
  property_count: 4
  slug: amazon-rekognition-search-users-response
- name: StartCelebrityRecognitionRequest
  property_count: 4
  slug: amazon-rekognition-start-celebrity-recognition-request
- name: StartCelebrityRecognitionResponse
  property_count: 1
  slug: amazon-rekognition-start-celebrity-recognition-response
- name: StartContentModerationRequest
  property_count: 5
  slug: amazon-rekognition-start-content-moderation-request
- name: StartContentModerationResponse
  property_count: 1
  slug: amazon-rekognition-start-content-moderation-response
- name: StartFaceLivenessSessionResponse
  property_count: 2
  slug: amazon-rekognition-start-face-liveness-session-response
- name: StartFaceSearchRequest
  property_count: 6
  slug: amazon-rekognition-start-face-search-request
- name: StartFaceSearchResponse
  property_count: 1
  slug: amazon-rekognition-start-face-search-response
- name: StartLabelDetectionRequest
  property_count: 7
  slug: amazon-rekognition-start-label-detection-request
- name: StartLabelDetectionResponse
  property_count: 1
  slug: amazon-rekognition-start-label-detection-response
- name: StartMediaAnalysisJobRequest
  property_count: 6
  slug: amazon-rekognition-start-media-analysis-job-request
- name: StartMediaAnalysisJobResponse
  property_count: 1
  slug: amazon-rekognition-start-media-analysis-job-response
- name: StartProjectVersionRequest
  property_count: 3
  slug: amazon-rekognition-start-project-version-request
- name: StartProjectVersionResponse
  property_count: 1
  slug: amazon-rekognition-start-project-version-response
- name: StartStreamProcessorRequest
  property_count: 3
  slug: amazon-rekognition-start-stream-processor-request
- name: StartTextDetectionRequest
  property_count: 5
  slug: amazon-rekognition-start-text-detection-request
- name: StartTextDetectionResponse
  property_count: 1
  slug: amazon-rekognition-start-text-detection-response
- name: StartVideoJobResponse
  property_count: 1
  slug: amazon-rekognition-start-video-job-response
- name: StopProjectVersionResponse
  property_count: 1
  slug: amazon-rekognition-stop-project-version-response
- name: UpdateStreamProcessorRequest
  property_count: 5
  slug: amazon-rekognition-update-stream-processor-request
- name: Video
  property_count: 1
  slug: amazon-rekognition-video
json_structures:
- name: Amazon Rekognition Bounding Box Structure
  property_count: 4
  slug: amazon-rekognition-bounding-box-structure
- name: Amazon Rekognition Compare Faces Request Structure
  property_count: 4
  slug: amazon-rekognition-compare-faces-request-structure
- name: Amazon Rekognition Compare Faces Response Structure
  property_count: 3
  slug: amazon-rekognition-compare-faces-response-structure
- name: Amazon Rekognition Create Collection Request Structure
  property_count: 2
  slug: amazon-rekognition-create-collection-request-structure
- name: Amazon Rekognition Create Collection Response Structure
  property_count: 3
  slug: amazon-rekognition-create-collection-response-structure
- name: Amazon Rekognition Create Face Liveness Session Request Structure
  property_count: 3
  slug: amazon-rekognition-create-face-liveness-session-request-structure
- name: Amazon Rekognition Create Face Liveness Session Response Structure
  property_count: 1
  slug: amazon-rekognition-create-face-liveness-session-response-structure
- name: Amazon Rekognition Detect Custom Labels Request Structure
  property_count: 4
  slug: amazon-rekognition-detect-custom-labels-request-structure
- name: Amazon Rekognition Detect Custom Labels Response Structure
  property_count: 1
  slug: amazon-rekognition-detect-custom-labels-response-structure
- name: Amazon Rekognition Detect Faces Request Structure
  property_count: 2
  slug: amazon-rekognition-detect-faces-request-structure
- name: Amazon Rekognition Detect Faces Response Structure
  property_count: 2
  slug: amazon-rekognition-detect-faces-response-structure
- name: Amazon Rekognition Detect Labels Request Structure
  property_count: 5
  slug: amazon-rekognition-detect-labels-request-structure
- name: Amazon Rekognition Detect Labels Response Structure
  property_count: 4
  slug: amazon-rekognition-detect-labels-response-structure
- name: Amazon Rekognition Detect Moderation Labels Request Structure
  property_count: 4
  slug: amazon-rekognition-detect-moderation-labels-request-structure
- name: Amazon Rekognition Detect Moderation Labels Response Structure
  property_count: 4
  slug: amazon-rekognition-detect-moderation-labels-response-structure
- name: Amazon Rekognition Detect Text Response Structure
  property_count: 2
  slug: amazon-rekognition-detect-text-response-structure
- name: Amazon Rekognition Detectlabelsresponse Structure
  property_count: 3
  slug: amazon-rekognition-detectlabelsresponse-structure
- name: Amazon Rekognition Face Detail Structure
  property_count: 6
  slug: amazon-rekognition-face-detail-structure
- name: Amazon Rekognition Get Face Liveness Session Results Request Structure
  property_count: 1
  slug: amazon-rekognition-get-face-liveness-session-results-request-structure
- name: Amazon Rekognition Get Face Liveness Session Results Response Structure
  property_count: 5
  slug: amazon-rekognition-get-face-liveness-session-results-response-structure
- name: Amazon Rekognition Get Label Detection Response Structure
  property_count: 7
  slug: amazon-rekognition-get-label-detection-response-structure
- name: Amazon Rekognition Get Video Job Result Request Structure
  property_count: 5
  slug: amazon-rekognition-get-video-job-result-request-structure
- name: Amazon Rekognition Image Only Request Structure
  property_count: 1
  slug: amazon-rekognition-image-only-request-structure
- name: Amazon Rekognition Image Structure
  property_count: 2
  slug: amazon-rekognition-image-structure
- name: Amazon Rekognition Index Faces Request Structure
  property_count: 6
  slug: amazon-rekognition-index-faces-request-structure
- name: Amazon Rekognition Index Faces Response Structure
  property_count: 4
  slug: amazon-rekognition-index-faces-response-structure
- name: Amazon Rekognition Label Structure
  property_count: 4
  slug: amazon-rekognition-label-structure
- name: Amazon Rekognition List Collections Response Structure
  property_count: 3
  slug: amazon-rekognition-list-collections-response-structure
- name: Amazon Rekognition Notification Channel Structure
  property_count: 2
  slug: amazon-rekognition-notification-channel-structure
- name: Amazon Rekognition Recognize Celebrities Response Structure
  property_count: 2
  slug: amazon-rekognition-recognize-celebrities-response-structure
- name: Amazon Rekognition S3 Object Structure
  property_count: 3
  slug: amazon-rekognition-s3-object-structure
- name: Amazon Rekognition Search Faces By Image Request Structure
  property_count: 5
  slug: amazon-rekognition-search-faces-by-image-request-structure
- name: Amazon Rekognition Search Faces By Image Response Structure
  property_count: 4
  slug: amazon-rekognition-search-faces-by-image-response-structure
- name: Amazon Rekognition Start Label Detection Request Structure
  property_count: 7
  slug: amazon-rekognition-start-label-detection-request-structure
- name: Amazon Rekognition Start Video Job Response Structure
  property_count: 1
  slug: amazon-rekognition-start-video-job-response-structure
- name: Amazon Rekognition Video Structure
  property_count: 1
  slug: amazon-rekognition-video-structure
jsonld:
- class_count: 30
  name: Amazon Rekognition Context
  property_count: 108
  slug: amazon-rekognition-context
layout: provider
mcp_servers:
- description: Remote MCP server at aws-mcp.us-east-1.api.aws.
  name: Amazon Rekognition MCP servers
  slug: amazon-rekognition-mcp-servers
modified: '2026-12-24'
name: Amazon Rekognition
nav: Providers
network: true
overview: 'Amazon Rekognition publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 19 APIs, including Celebrity Recognition API, Content Moderation API, Custom Labels API, and 16 more. Tagged areas include Amazon Web Services, Celebrity Recognition, Computer Vision, Content Moderation, and Custom Labels.


  The Amazon Rekognition catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  Amazon Rekognition''s developer surface includes getting-started guide, API reference, signup flow, authentication, changelog, CLI, developer portal, and 180 more developer resources.'
plans:
- name: Amazon Rekognition Plans Pricing
  plan_count: 13
  slug: amazon-rekognition-plans-pricing
- name: Amazon Rekognition Price Estimates
  plan_count: 0
  slug: amazon-rekognition-price-estimates
random_paper: 4
rate_limits:
- limit_count: 11
  name: Amazon Rekognition Rate Limits
  slug: amazon-rekognition-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Amazon Rekognition — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: amazon-rekognition-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Amazon Rekognition API Rules
  rule_count: 64
  severity_counts:
    error: 60
    hint: 0
    info: 1
    warn: 3
  slug: amazon-rekognition-rules
- authorship: generated
  effective_rule_count: 64
  extends:
  - spectral:oas
  name: Amazon Rekognition API Rules
  rule_count: 23
  severity_counts:
    error: 8
    hint: 0
    info: 2
    warn: 13
  slug: amazon-rekognition-spectral-rules
score:
  band: exemplar
  composite: 77.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.27
      facet: regulatory
      mean: 17.9
      score: 33.0
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 74.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 77.56
  coverage:
    artifact_dirs: 49
    catalog_earned: 93.0
    catalog_earned_first_party: 24.0
    catalog_gap: 22.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -3.5
  facets:
    access_clarity: 95.7
    contract_governance: 31.8
    contract_quality: 70.6
    developer_ergonomics: 82.0
    discoverability: 76.7
    operational_transparency: 78.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 81.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 6
      marker_coverage: 73.7
      total: 19
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: fedramp
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 33.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/amazon-rekognition/amazon-rekognition-2026-06-20T171807.png
security:
- kind: authentication
  name: Amazon Rekognition Authentication
  slug: amazon-rekognition-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Amazon Rekognition Domain Security
  slug: amazon-rekognition-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Amazon Rekognition Vulnerability Disclosure
  slug: amazon-rekognition-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Amazon Rekognition Trust Center
  slug: amazon-rekognition-trust-center
  summary_line: trust center published
skill_count: 10
skills:
- name: celebrity-scene-context
  slug: amazon-rekognition-celebrity-scene-context
  url: https://artifacts.apis.io/amazon-rekognition/skills/amazon-rekognition-celebrity-scene-context.md
- name: compare-faces
  slug: amazon-rekognition-compare-faces
  url: https://artifacts.apis.io/amazon-rekognition/skills/amazon-rekognition-compare-faces.md
- name: custom-labels-and-moderate
  slug: amazon-rekognition-custom-labels-and-moderate
  url: https://artifacts.apis.io/amazon-rekognition/skills/amazon-rekognition-custom-labels-and-moderate.md
- name: enroll-and-search-face
  slug: amazon-rekognition-enroll-and-search-face
  url: https://artifacts.apis.io/amazon-rekognition/skills/amazon-rekognition-enroll-and-search-face.md
- name: face-liveness-session
  slug: amazon-rekognition-face-liveness-session
  url: https://artifacts.apis.io/amazon-rekognition/skills/amazon-rekognition-face-liveness-session.md
- name: label-and-moderate-image
  slug: amazon-rekognition-label-and-moderate-image
  url: https://artifacts.apis.io/amazon-rekognition/skills/amazon-rekognition-label-and-moderate-image.md
- name: quality-gated-enrollment
  slug: amazon-rekognition-quality-gated-enrollment
  url: https://artifacts.apis.io/amazon-rekognition/skills/amazon-rekognition-quality-gated-enrollment.md
- name: text-and-moderation-screen
  slug: amazon-rekognition-text-and-moderation-screen
  url: https://artifacts.apis.io/amazon-rekognition/skills/amazon-rekognition-text-and-moderation-screen.md
- name: verify-face-against-collection
  slug: amazon-rekognition-verify-face-against-collection
  url: https://artifacts.apis.io/amazon-rekognition/skills/amazon-rekognition-verify-face-against-collection.md
- name: video-label-detection
  slug: amazon-rekognition-video-label-detection
  url: https://artifacts.apis.io/amazon-rekognition/skills/amazon-rekognition-video-label-detection.md
slug: amazon-rekognition
tags:
- Amazon Web Services
- Celebrity Recognition
- Computer Vision
- Content Moderation
- Custom Labels
- Deep Learning
- Face Liveness
- Facial Recognition
- Image Analysis
- Machine Learning
- Object Detection
- Text Detection
- Video Analysis
use_cases:
- description: Verify user identities by comparing selfies to ID documents or previously stored face images for onboarding and authentication.
  name: Identity Verification
- description: Automatically moderate user-generated content on platforms to detect and filter explicit or inappropriate imagery.
  name: Content Moderation
- description: Build searchable image and video archives by automatically tagging media with detected labels, faces, and text.
  name: Searchable Media Libraries
- description: Monitor camera feeds to detect whether workers are wearing required personal protective equipment in industrial settings.
  name: Workplace Safety Compliance
- description: Prevent identity fraud during digital onboarding by using face liveness detection to confirm real users.
  name: Fraud Prevention
- description: Analyze in-store camera feeds to track customer behavior, measure foot traffic, and optimize product placement.
  name: Smart Retail Analytics
- description: Search video archives for persons of interest by comparing faces against a known collection.
  name: Public Safety and Security
- description: Automatically tag celebrities in photos and videos for media companies to improve content discoverability.
  name: Media and Entertainment
- description: Train custom classifiers to detect proprietary products, logos, brand assets, or industry-specific objects.
  name: Custom Object Detection
website: https://aws.amazon.com/rekognition/
---
