---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: three_quarters
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: full
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 64
  human_in_the_loop: 3
  name: One Codex Agentic Access
  operation_count: 170
  slug: one-codex-agentic-access
  summary_line: 170 operations · 64 acting · 3 human-in-the-loop
api_count: 1
apis:
- baseURL: https://app.onecodex.com/api/v1/
  baseurl_source: declared
  description: The Account API from One Codex — 1 operation(s) for account.
  name: One Codex Account API
  phrasing_intents:
  - id: get_account_instances
    intent: Get my account details
    question: What account details does One Codex return for my user?
  phrasing_ops: 1
  slug: one-codex-account-api
- baseURL: https://app.onecodex.com/api/v1/
  baseurl_source: declared
  conformant_ops: 1
  description: The Alignments API from One Codex — 9 operation(s) for alignments.
  name: One Codex Alignments API
  phrasing_intents:
  - id: get_alignments_instances
    intent: List my alignments
    question: Which alignments have I run on my samples?
  - id: get_alignments_instances_public
    intent: List public alignments
    question: What public alignments are available to me?
  - id: get_alignments_self
    intent: Get an alignment
    question: How do I check the status of one alignment?
  - id: post_alignments_cancel
    intent: Cancel an alignment
    question: How do I stop an alignment that is still running?
  - id: get_alignments_file_details
    intent: Get alignment file details
    question: Which files were used in an alignment?
  - id: delete_alignments_files
    intent: Delete files from an alignment
    question: How do I remove files from an alignment?
  - id: get_alignments_files
    intent: List files in an alignment
    question: What files are attached to an alignment?
  - id: get_alignments_logs
    intent: Get an alignment's logs
    question: How do I see the logs for an alignment?
  phrasing_ops: 10
  slug: one-codex-alignments-api
- baseURL: https://app.onecodex.com/api/v1/
  baseurl_source: declared
  conformant_ops: 1
  description: The Analyses API from One Codex — 9 operation(s) for analyses.
  name: One Codex Analyses API
  phrasing_intents:
  - id: get_analyses_instances
    intent: List my analyses
    question: Which microbial analyses have I run?
  - id: get_analyses_instances_public
    intent: List public analyses
    question: Can I see analyses shared with me?
  - id: get_analyses_self
    intent: Get an analysis
    question: How do I check the status of one analysis?
  - id: post_analyses_cancel
    intent: Cancel an analysis
    question: Can I stop an analysis that is still running?
  - id: get_analyses_file_details
    intent: Get an analysis's file details
    question: Which files were used in an analysis?
  - id: delete_analyses_files
    intent: Delete an analysis's files
    question: Can I remove files from an analysis?
  - id: get_analyses_files
    intent: List files of an analysis
    question: What files does an analysis have?
  - id: get_analyses_logs
    intent: Read an analysis's logs
    question: How do I see the logs of an analysis?
  phrasing_ops: 10
  slug: one-codex-analyses-api
- baseURL: https://app.onecodex.com/api/v1/
  baseurl_source: declared
  description: The Annotation Sets API from One Codex — 4 operation(s) for annotation sets.
  name: One Codex Annotation Sets API
  phrasing_intents:
  - id: get_annotation_sets_instances
    intent: List annotation sets
    question: Which annotation sets have I created for my samples?
  - id: get_annotation_sets_self
    intent: Get an annotation set
    question: What annotations are in a specific annotation set?
  - id: post_annotation_sets_download_csv
    intent: Download an annotation set as CSV
    question: Can I export an annotation set to a CSV file?
  - id: post_annotation_sets_download_uri
    intent: Get a download link for an annotation set
    question: Can I get a download link for an annotation set?
  phrasing_ops: 4
  slug: one-codex-annotation-sets-api
- baseURL: https://app.onecodex.com/api/v1/
  baseurl_source: declared
  description: The Assemblies API from One Codex — 3 operation(s) for assemblies.
  name: One Codex Assemblies API
  phrasing_intents:
  - id: get_assemblies_instances
    intent: List genome assemblies
    question: Which genome assemblies have I uploaded?
  - id: get_assemblies_self
    intent: Get one genome assembly
    question: How do I see the details of one assembly?
  - id: post_assemblies_download_uri
    intent: Get a download link for an assembly
    question: How do I download an assembly file?
  phrasing_ops: 3
  slug: one-codex-assemblies-api
- baseURL: https://app.onecodex.com/api/v1/
  baseurl_source: declared
  description: The Assets API from One Codex — 5 operation(s) for assets.
  name: One Codex Assets API
  phrasing_intents:
  - id: get_assets_instances
    intent: List uploaded assets
    question: Which files have I uploaded to One Codex?
  - id: post_assets_instances_confirm_multipart_upload
    intent: Confirm a multipart upload
    question: How do I finish a large file upload I started with a multipart upload?
  - id: post_assets_instances_init_multipart_upload
    intent: Start a multipart upload
    question: How do I begin a multipart upload for a large file?
  - id: delete_assets_self
    intent: Delete an uploaded asset
    question: How do I delete an uploaded file?
  - id: get_assets_self
    intent: Get an uploaded asset
    question: What are the details of one uploaded asset?
  - id: patch_assets_self
    intent: Rename an uploaded asset
    question: How do I rename an uploaded asset?
  - id: post_assets_download_uri
    intent: Get a download link for an asset
    question: How do I get a link to download an uploaded asset?
  phrasing_ops: 7
  slug: one-codex-assets-api
- baseURL: https://app.onecodex.com/api/v1/
  baseurl_source: declared
  conformant_ops: 1
  description: The Classifications API from One Codex — 11 operation(s) for classifications.
  name: One Codex Classifications API
  phrasing_intents:
  - id: get_classifications_instances
    intent: List classification runs
    question: Which microbial classification runs have I submitted?
  - id: get_classifications_instances_public
    intent: List public classification runs
    question: Can I see classification runs shared with me?
  - id: get_classifications_self
    intent: Get a classification run
    question: What is the status of one classification run?
  - id: post_classifications_cancel
    intent: Cancel a classification run
    question: How do I stop a classification run I started?
  - id: get_classifications_file_details
    intent: Get the file details of a classification
    question: Which sample file was used in a classification run?
  - id: delete_classifications_files
    intent: Remove files from a classification
    question: How do I delete files from a classification run?
  - id: get_classifications_files
    intent: List files in a classification
    question: What files are attached to a classification run?
  - id: get_classifications_logs
    intent: Get logs of a classification run
    question: Where can I see the logs of a classification run?
  phrasing_ops: 12
  slug: one-codex-classifications-api
- baseURL: https://app.onecodex.com/api/v1/
  baseurl_source: declared
  conformant_ops: 1
  description: The Controls API from One Codex — 9 operation(s) for controls.
  name: One Codex Controls API
  phrasing_intents:
  - id: get_controls_instances
    intent: List microbial control runs
    question: Which microbial control runs have been run on my samples?
  - id: get_controls_instances_public
    intent: List public microbial control runs
    question: What public microbial control runs are available to share?
  - id: get_controls_self
    intent: Get a microbial control run
    question: How do I look up one microbial control run by ID?
  - id: post_controls_cancel
    intent: Cancel a microbial control run
    question: Can I stop a microbial control run that's still running?
  - id: get_controls_file_details
    intent: Get a control run's file details
    question: Where are the files from a microbial control run stored?
  - id: delete_controls_files
    intent: Delete files from a control run
    question: Can I remove the files from a microbial control run?
  - id: get_controls_files
    intent: List files from a control run
    question: Which files came back from a microbial control run?
  - id: get_controls_logs
    intent: Get a control's access logs
    question: Who has looked at or changed a control and when?
  phrasing_ops: 10
  slug: one-codex-controls-api
- baseURL: https://app.onecodex.com/api/v1/
  baseurl_source: declared
  description: The Documents API from One Codex — 9 operation(s) for documents.
  name: One Codex Documents API
  phrasing_intents:
  - id: get_documents_instances
    intent: List uploaded documents
    question: Which documents have I uploaded to One Codex?
  - id: post_documents_instances_confirm_upload
    intent: Confirm an uploaded document
    question: How do I make an uploaded document available for analysis?
  - id: post_documents_instances_init_multipart_upload
    intent: Start a direct-to-S3 multipart upload
    question: Can I upload a large document directly to S3?
  - id: post_documents_instances_init_upload
    intent: Start a legacy document upload
    question: How do I start a document upload with the older init endpoint?
  - id: delete_documents_self
    intent: Delete an uploaded document
    question: How do I delete a document I uploaded?
  - id: get_documents_self
    intent: Get an uploaded document
    question: How do I view one uploaded document?
  - id: post_documents_add_user
    intent: Share a document with a user
    question: How do I share an uploaded document with a colleague?
  - id: post_documents_download_uri
    intent: Get a download link for a document
    question: How do I get a link to download an uploaded document?
  phrasing_ops: 10
  slug: one-codex-documents-api
- baseURL: https://app.onecodex.com/api/v1/
  baseurl_source: declared
  description: The Events API from One Codex — 2 operation(s) for events.
  name: One Codex Events API
  phrasing_intents:
  - id: get_events_instances
    intent: List events
    question: What events have happened in my One Codex account?
  - id: get_events_self
    intent: Get an event
    question: What happened in a specific event?
  phrasing_ops: 2
  slug: one-codex-events-api
- baseURL: https://app.onecodex.com/api/v1/
  baseurl_source: declared
  conformant_ops: 1
  description: The Functional Profiles API from One Codex — 10 operation(s) for functional profiles.
  name: One Codex Functional Profiles API
  phrasing_intents:
  - id: get_functional_profiles_instances
    intent: List functional profiles
    question: Which functional profiles have been run for a sample?
  - id: get_functional_profiles_instances_public
    intent: List public functional profiles
    question: What functional profiles are public?
  - id: get_functional_profiles_self
    intent: Get a functional profile
    question: How do I view one functional profile?
  - id: post_functional_profiles_cancel
    intent: Cancel a functional profile
    question: How do I cancel a functional profile I started?
  - id: get_functional_profiles_file_details
    intent: Get file details for a functional profile
    question: Which files were used to generate a functional profile?
  - id: delete_functional_profiles_files
    intent: Delete files from a functional profile
    question: How do I remove files from a functional profile?
  - id: get_functional_profiles_files
    intent: List files of a functional profile
    question: What files belong to a functional profile?
  - id: get_functional_profiles_filtered_results
    intent: Get filtered results of a functional profile
    question: How do I see a functional profile's results for one functional group and metric?
  phrasing_ops: 11
  slug: one-codex-functional-profiles-api
- baseURL: https://app.onecodex.com/api/v1/
  baseurl_source: declared
  description: The Genomes API from One Codex — 2 operation(s) for genomes.
  name: One Codex Genomes API
  phrasing_intents:
  - id: get_genomes_instances
    intent: List genomes
    question: Which genomes are in my One Codex account?
  - id: get_genomes_self
    intent: Get a genome
    question: How do I look up one genome by its ID?
  phrasing_ops: 2
  slug: one-codex-genomes-api
- baseURL: https://app.onecodex.com/api/v1/
  baseurl_source: declared
  conformant_ops: 1
  description: The Jobs API from One Codex — 4 operation(s) for jobs.
  name: One Codex Jobs API
  phrasing_intents:
  - id: get_jobs_instances
    intent: List analysis jobs
    question: Which analysis jobs have I run on One Codex?
  - id: post_jobs_instances
    intent: Create an analysis job
    question: How do I create a new analysis job that runs a Nextflow pipeline?
  - id: get_jobs_self
    intent: Get an analysis job
    question: How do I look up one analysis job by its ID?
  - id: patch_jobs_self
    intent: Update an analysis job
    question: Can I change the script or image of an existing job?
  - id: get_jobs_details
    intent: Get an analysis job's details
    question: How do I see the full details of an analysis job?
  - id: post_jobs_run
    intent: Run an analysis job on a sample
    question: How do I run an analysis job on a specific sample?
  phrasing_ops: 6
  slug: one-codex-jobs-api
- baseURL: https://app.onecodex.com/api/v1/
  baseurl_source: declared
  conformant_ops: 0
  description: The Metadata API from One Codex — 2 operation(s) for metadata.
  name: One Codex Metadata API
  phrasing_intents:
  - id: get_metadata_instances
    intent: List sample metadata records
    question: Which samples have metadata in my account?
  - id: get_metadata_self
    intent: Get a sample metadata record
    question: What are the details of one sample's metadata?
  - id: patch_metadata_self
    intent: Update a sample metadata record
    question: How do I change the library type or platform on a sample?
  phrasing_ops: 3
  slug: one-codex-metadata-api
- baseURL: https://app.onecodex.com/api/v1/
  baseurl_source: declared
  conformant_ops: 1
  description: The Mlsts API from One Codex — 9 operation(s) for mlsts.
  name: One Codex Mlsts API
  phrasing_intents:
  - id: get_mlsts_instances
    intent: List MLST runs
    question: Which MLST runs have I started?
  - id: get_mlsts_instances_public
    intent: List public MLST runs
    question: What MLST runs are public?
  - id: get_mlsts_self
    intent: Get an MLST run
    question: How do I check the status of one MLST run?
  - id: post_mlsts_cancel
    intent: Cancel an MLST run
    question: Can I cancel an MLST run that's still running?
  - id: get_mlsts_file_details
    intent: Get MLST file details
    question: What files were used in an MLST run?
  - id: delete_mlsts_files
    intent: Delete files of an MLST run
    question: Can I delete the files attached to an MLST run?
  - id: get_mlsts_files
    intent: List files of an MLST run
    question: Which files belong to an MLST run?
  - id: get_mlsts_logs
    intent: Get logs of an MLST run
    question: Where can I see the logs of an MLST run?
  phrasing_ops: 10
  slug: one-codex-mlsts-api
- baseURL: https://app.onecodex.com/api/v1/
  baseurl_source: declared
  conformant_ops: 1
  description: The Panels API from One Codex — 9 operation(s) for panels.
  name: One Codex Panels API
  phrasing_intents:
  - id: get_panels_instances
    intent: List panels
    question: Which panels have been created in my account?
  - id: get_panels_instances_public
    intent: List public panels
    question: What panels are shared publicly?
  - id: get_panels_self
    intent: Get a panel
    question: How do I look up one panel by its ID?
  - id: post_panels_cancel
    intent: Cancel a panel
    question: How do I stop a panel that is still running?
  - id: get_panels_file_details
    intent: Get a panel's file details
    question: Which files were used to create a panel?
  - id: delete_panels_files
    intent: Remove a panel's files
    question: How do I delete the files attached to a panel?
  - id: get_panels_files
    intent: List a panel's files
    question: What files are attached to a panel?
  - id: get_panels_logs
    intent: Get a panel's logs
    question: Where can I see the logs of a panel?
  phrasing_ops: 10
  slug: one-codex-panels-api
- baseURL: https://app.onecodex.com/api/v1/
  baseurl_source: declared
  conformant_ops: 1
  description: The Projects API from One Codex — 7 operation(s) for projects.
  name: One Codex Projects API
  phrasing_intents:
  - id: get_projects_instances
    intent: List my projects
    question: Which projects have I created?
  - id: post_projects_instances
    intent: Create a project
    question: How do I create a new project?
  - id: get_projects_instances_public
    intent: List public projects
    question: What public projects are available?
  - id: delete_projects_self
    intent: Delete a project
    question: How do I delete a project?
  - id: get_projects_self
    intent: Get a project
    question: How do I look up one project by id?
  - id: patch_projects_self
    intent: Rename or redescribe a project
    question: Can I rename a project?
  - id: post_projects_add_user
    intent: Share a project with a user
    question: How do I share a project with a colleague?
  - id: post_projects_change_sharing
    intent: Make a project public or private
    question: How do I make a project public?
  phrasing_ops: 10
  slug: one-codex-projects-api
- baseURL: https://app.onecodex.com/api/v1/
  baseurl_source: declared
  conformant_ops: 1
  description: The Reports API from One Codex — 9 operation(s) for reports.
  name: One Codex Reports API
  phrasing_intents:
  - id: get_reports_instances
    intent: List analysis reports
    question: Which analysis reports have I run?
  - id: get_reports_instances_public
    intent: List public reports
    question: What public reports are available?
  - id: get_reports_self
    intent: Get an analysis report
    question: How do I view the results of one report?
  - id: post_reports_cancel
    intent: Cancel an analysis report
    question: Can I stop a report that is still running?
  - id: get_reports_file_details
    intent: Get a report's file details
    question: Which files were used in a report?
  - id: delete_reports_files
    intent: Remove files from a report
    question: Can I remove files from a report?
  - id: get_reports_files
    intent: List files attached to a report
    question: What files are attached to a report?
  - id: get_reports_logs
    intent: View a report's logs
    question: What happened during a report's run?
  phrasing_ops: 10
  slug: one-codex-reports-api
- baseURL: https://app.onecodex.com/api/v1/
  baseurl_source: declared
  conformant_ops: 1
  description: The Samples API from One Codex — 11 operation(s) for samples.
  name: One Codex Samples API
  phrasing_intents:
  - id: get_samples_instances
    intent: List my samples
    question: Which samples have I uploaded to One Codex?
  - id: post_samples_instances_cancel_upload
    intent: Cancel an upload
    question: How do I cancel a sample upload that's still in progress?
  - id: post_samples_instances_confirm_upload
    intent: Confirm a sample upload
    question: How do I confirm a sample upload once the file is on S3?
  - id: post_samples_instances_import
    intent: Import a sample from a URI
    question: How do I import a sample from a file URI?
  - id: post_samples_instances_init_multipart_upload
    intent: Start a direct-to-S3 multipart upload
    question: Can I upload a large sample directly to S3 without going through the server?
  - id: post_samples_instances_init_upload
    intent: Start a sample upload
    question: How do I start uploading a FASTA or FASTQ file?
  - id: get_samples_instances_organization
    intent: List samples across the organization
    question: Which samples has my whole organization uploaded?
  - id: post_samples_instances_preupload
    intent: Pre-upload a sample
    question: Can I register a sample before uploading its file?
  phrasing_ops: 13
  slug: one-codex-samples-api
- baseURL: https://app.onecodex.com/api/v1/
  baseurl_source: declared
  conformant_ops: 0
  description: The Sequencing API from One Codex — 4 operation(s) for sequencing.
  name: One Codex Sequencing API
  phrasing_intents:
  - id: get_sequencing_instances_batches
    intent: List sequencing batches
    question: Which sequencing batches have been registered?
  - id: post_sequencing_instances_batches_register
    intent: Register a sequencing batch
    question: How do I register a batch of samples for sequencing?
  - id: get_sequencing_batches
    intent: Get a sequencing batch
    question: What is the status of a sequencing batch?
  - id: get_sequencing_batches_samples
    intent: List samples in a sequencing batch
    question: Which samples are in a sequencing batch?
  phrasing_ops: 4
  slug: one-codex-sequencing-api
- baseURL: https://app.onecodex.com/api/v1/
  baseurl_source: declared
  conformant_ops: 1
  description: The Tags API from One Codex — 2 operation(s) for tags.
  name: One Codex Tags API
  phrasing_intents:
  - id: get_tags_instances
    intent: List tags
    question: What tags have been created in my account?
  - id: post_tags_instances
    intent: Tag a sample
    question: How do I tag a sample with a new tag?
  - id: get_tags_self
    intent: Get a tag
    question: What sample is a given tag attached to?
  phrasing_ops: 3
  slug: one-codex-tags-api
- baseURL: https://app.onecodex.com/api/v1/
  baseurl_source: declared
  description: The Taxa API from One Codex — 5 operation(s) for taxa.
  name: One Codex Taxa API
  phrasing_intents:
  - id: get_taxa_instances
    intent: List microbial taxa
    question: Which microbial taxa are in my database?
  - id: get_taxa_self
    intent: Get a microbial taxon
    question: What is the name and classification of a taxon?
  - id: get_taxa_genomes
    intent: List genomes of a taxon
    question: Which genomes are assigned to a taxon?
  - id: get_taxa_parents
    intent: Get a taxon's parent taxa
    question: Which higher taxa contain a given taxon?
  - id: get_taxa_reference_assembly
    intent: Get a taxon's reference assembly
    question: What reference genome assembly is used for a taxon?
  phrasing_ops: 5
  slug: one-codex-taxa-api
- baseURL: https://app.onecodex.com/api/v1/
  baseurl_source: declared
  conformant_ops: 0
  description: The Users API from One Codex — 2 operation(s) for users.
  name: One Codex Users API
  phrasing_intents:
  - id: get_users_instances
    intent: List users
    question: Who are the users in my One Codex account?
  - id: get_users_self
    intent: Get a user
    question: How do I look up one user by ID?
  phrasing_ops: 2
  slug: one-codex-users-api
- baseURL: https://app.onecodex.com/api/v1/
  baseurl_source: declared
  description: The Webhooks API from One Codex — 2 operation(s) for webhooks.
  name: One Codex Webhooks API
  phrasing_intents:
  - id: get_webhooks_instances
    intent: List webhooks
    question: Which webhooks are configured on my account?
  - id: get_webhooks_self
    intent: Get a webhook
    question: What URL and events does a specific webhook send to?
  phrasing_ops: 2
  slug: one-codex-webhooks-api
- baseURL: https://app.onecodex.com/api/v1/
  baseurl_source: declared
  conformant_ops: 0
  description: The Workflows API from One Codex — 9 operation(s) for workflows.
  name: One Codex Workflows API
  phrasing_intents:
  - id: get_workflows_instances
    intent: List my workflows
    question: Which workflows have I run?
  - id: get_workflows_instances_public
    intent: List public workflows
    question: What public workflows are available to everyone?
  - id: get_workflows_self
    intent: Get a workflow
    question: What are the details of one workflow?
  - id: post_workflows_cancel
    intent: Cancel a workflow
    question: How do I stop a workflow that is still running?
  - id: get_workflows_file_details
    intent: Get a workflow's file details
    question: Which files were used in a workflow?
  - id: delete_workflows_files
    intent: Delete files from a workflow
    question: How do I remove files from a workflow?
  - id: get_workflows_files
    intent: List files in a workflow
    question: What files are attached to a workflow?
  - id: get_workflows_logs
    intent: Get a workflow's logs
    question: Where can I see the log output of a workflow?
  phrasing_ops: 10
  slug: one-codex-workflows-api
artifact_total: 61
asyncapis:
- description: ''
  name: One Codex Webhooks
  slug: one-codex-webhooks
collections:
- collection_type: open
  name: One Codex API (v1) Account API
  slug: open-one-codex-account-api
- collection_type: open
  name: One Codex API (v1) Account Alignments API
  slug: open-one-codex-alignments-api
- collection_type: open
  name: One Codex API (v1) Account Analyses API
  slug: open-one-codex-analyses-api
- collection_type: open
  name: One Codex API (v1) Account Annotation Sets API
  slug: open-one-codex-annotation-sets-api
- collection_type: open
  name: One Codex API (v1) Account Assemblies API
  slug: open-one-codex-assemblies-api
- collection_type: open
  name: One Codex API (v1) Account Assets API
  slug: open-one-codex-assets-api
- collection_type: open
  name: One Codex API (v1) Account Classifications API
  slug: open-one-codex-classifications-api
- collection_type: open
  name: One Codex API (v1) Account Controls API
  slug: open-one-codex-controls-api
- collection_type: open
  name: One Codex API (v1) Account Documents API
  slug: open-one-codex-documents-api
- collection_type: open
  name: One Codex API (v1) Account Events API
  slug: open-one-codex-events-api
- collection_type: open
  name: One Codex API (v1) Account Functional Profiles API
  slug: open-one-codex-functional-profiles-api
- collection_type: open
  name: One Codex API (v1) Account Genomes API
  slug: open-one-codex-genomes-api
- collection_type: open
  name: One Codex API (v1) Account Jobs API
  slug: open-one-codex-jobs-api
- collection_type: open
  name: One Codex API (v1) Account Metadata API
  slug: open-one-codex-metadata-api
- collection_type: open
  name: One Codex API (v1) Account Mlsts API
  slug: open-one-codex-mlsts-api
- collection_type: open
  name: One Codex API (v1) Account Panels API
  slug: open-one-codex-panels-api
- collection_type: open
  name: One Codex API (v1) Account Projects API
  slug: open-one-codex-projects-api
- collection_type: open
  name: One Codex API (v1) Account Reports API
  slug: open-one-codex-reports-api
- collection_type: open
  name: One Codex API (v1) Account Samples API
  slug: open-one-codex-samples-api
- collection_type: open
  name: One Codex API (v1) Account Sequencing API
  slug: open-one-codex-sequencing-api
- collection_type: open
  name: One Codex API (v1) Account Tags API
  slug: open-one-codex-tags-api
- collection_type: open
  name: One Codex API (v1) Account Taxa API
  slug: open-one-codex-taxa-api
- collection_type: open
  name: One Codex API (v1) Account Users API
  slug: open-one-codex-users-api
- collection_type: open
  name: One Codex API (v1) Account Webhooks API
  slug: open-one-codex-webhooks-api
- collection_type: open
  name: One Codex API (v1) Account Workflows API
  slug: open-one-codex-workflows-api
common:
- group: commercial
  href: https://artifacts.apis.io/one-codex/plans/one-codex-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/one-codex-plans-pricing.yml
- group: company
  title: ''
  type: Blog
  url: https://www.onecodex.com/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.onecodex.com/blog/index.xml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.onecodex.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.onecodex.com/api-reference/api-documentation
- group: docs
  title: ''
  type: APIReference
  url: https://developer.onecodex.com/api-reference/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.onecodex.com/api-reference/getting-started
- group: company
  title: ''
  type: Website
  url: https://www.onecodex.com/
- group: start
  title: ''
  type: SignUp
  url: https://app.onecodex.com/login
- group: commercial
  title: ''
  type: Pricing
  url: https://www.onecodex.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.onecodex.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.onecodex.com/legal/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.onecodex.com/legal/privacy-20221018
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/onecodex
- group: operate
  title: ''
  type: StatusPage
  url: https://status.onecodex.com
- group: auth
  title: ''
  type: Compliance
  url: https://www.onecodex.com/security
- group: docs
  href: https://artifacts.apis.io/one-codex/openapi/_original/one-codex-openapi-original.json
  title: ''
  type: OpenAPI
  url: openapi/_original/one-codex-openapi-original.json
- group: other
  href: https://artifacts.apis.io/one-codex/overlays/one-codex-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/one-codex-openapi-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/one-codex/authentication/one-codex-authentication.yml
  title: ''
  type: Authentication
  url: authentication/one-codex-authentication.yml
- group: agent
  href: https://artifacts.apis.io/one-codex/agentic-access/one-codex-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/one-codex-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/one-codex/security/one-codex-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/one-codex-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/one-codex/security/one-codex-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/one-codex-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.onecodex.com/security
- group: build
  href: https://artifacts.apis.io/one-codex/packages/one-codex-packages.yml
  title: ''
  type: Packages
  url: packages/one-codex-packages.yml
- group: build
  href: https://artifacts.apis.io/one-codex/packages/one-codex-packages.yml
  title: ''
  type: SDKs
  url: packages/one-codex-packages.yml
- group: build
  href: https://artifacts.apis.io/one-codex/cli/one-codex-cli.yml
  title: ''
  type: CLI
  url: cli/one-codex-cli.yml
- group: agent
  href: https://artifacts.apis.io/one-codex/mcp/one-codex-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/one-codex-mcp.yml
- group: agent
  href: https://artifacts.apis.io/one-codex/llms/one-codex-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/one-codex-llms.txt
- group: agent
  href: https://artifacts.apis.io/one-codex/well-known/one-codex-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/one-codex-well-known.yml
- group: design
  href: https://artifacts.apis.io/one-codex/conventions/one-codex-conventions.yml
  title: ''
  type: Conventions
  url: conventions/one-codex-conventions.yml
- group: design
  href: https://artifacts.apis.io/one-codex/errors/one-codex-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/one-codex-problem-types.yml
- group: design
  href: https://artifacts.apis.io/one-codex/lifecycle/one-codex-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/one-codex-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/one-codex/conformance/one-codex-conformance.yml
  title: ''
  type: Conformance
  url: conformance/one-codex-conformance.yml
- group: design
  href: https://artifacts.apis.io/one-codex/data-model/one-codex-data-model.yml
  title: ''
  type: DataModel
  url: data-model/one-codex-data-model.yml
- group: design
  href: https://artifacts.apis.io/one-codex/asyncapi/one-codex-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/one-codex-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/one-codex/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/one-codex/terms/one-codex-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/one-codex-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/one-codex/privacy/one-codex-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/one-codex-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/one-codex/eligibility/one-codex-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/one-codex-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/one-codex/ai-preferences/one-codex-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/one-codex-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/one-codex/data-license/one-codex-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/one-codex-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/onecodex/onecodex-skill
created: '2026-07-17'
description: One Codex is a microbial genomics data platform for fast, reproducible microbiome sequencing and analysis. Its cloud platform pairs the "world's largest microbial reference database" with automated shotgun and amplicon pipelines, sample management, and collaboration for academic institutions, biotech companies, and clinical laboratories. Beyond the web application, One Codex exposes a RESTful JSON API (self-described with JSON Schema) covering samples, analyses, classifications, panels, alignments, MLST, functional profiles, jobs/workflows, projects, metadata, tags, documents, sequencing batches, events, and webhooks — plus an official `onecodex` Python client and CLI. The company also offers a Genome Library and end-to-end microbiome sequencing services. One Codex is a portfolio company of DCVC.
finops:
- has_sources: true
  method: derived
  name: One Codex Finops
  primary_unit: ''
  service_category: ''
  slug: one-codex-finops
  template: true
image: https://www.onecodex.com/wp-content/uploads/2019/03/one-codex-logo.png
layout: provider
modified: '2026-10-06'
name: One Codex
nav: Providers
network: true
overview: 'One Codex publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 25 APIs, including Account API, Alignments API, Analyses API, and 22 more. Tagged areas include Company, Genomics, Microbiome, Bioinformatics, and Metagenomics.


  The One Codex catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  One Codex''s developer surface includes engineering blog, documentation, API reference, getting-started guide, signup flow, pricing, authentication, and 35 more developer resources.'
plans:
- name: One Codex Plans Pricing
  plan_count: 0
  slug: one-codex-plans-pricing
random_paper: 18
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: One Codex API Rules
  rule_count: 54
  severity_counts:
    error: 49
    hint: 0
    info: 2
    warn: 3
  slug: one-codex-rules
score:
  band: strong
  composite: 58.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.36
      facet: regulatory
      mean: 12.1
      score: 27.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.5
  coverage:
    artifact_dirs: 38
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 31.8
    contract_quality: 63.0
    developer_ergonomics: 69.2
    discoverability: 73.2
    operational_transparency: 35.7
  previous_composite: 58.5
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 25
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 27.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/one-codex/one-codex-2026-08-07T190241.png
security:
- kind: authentication
  name: One Codex Authentication
  slug: one-codex-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: One Codex Domain Security
  slug: one-codex-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: One Codex Vulnerability Disclosure
  slug: one-codex-vulnerability-disclosure
  summary_line: Hackerone · contact published
skill_count: 3
skills:
- name: Organize samples into a project and share it
  slug: one-codex-organize-project
  url: https://artifacts.apis.io/one-codex/skills/one-codex-organize-project.md
- name: Run a versioned job/workflow on a sample and collect analysis output
  slug: one-codex-run-job-on-sample
  url: https://artifacts.apis.io/one-codex/skills/one-codex-run-job-on-sample.md
- name: Upload a sample and get its taxonomic classification
  slug: one-codex-upload-and-classify
  url: https://artifacts.apis.io/one-codex/skills/one-codex-upload-and-classify.md
slug: one-codex
tags:
- Company
- Genomics
- Microbiome
- Bioinformatics
- Metagenomics
- Life Sciences
- Sequencing
- Healthcare
- Data Platform
website: https://www.onecodex.com/
---
