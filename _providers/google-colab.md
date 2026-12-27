---
access_model:
  confidence: medium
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
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 43.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Google Colab Agentic Access
  operation_count: 3
  slug: google-colab-agentic-access
  summary_line: 3 operations
api_count: 3
apis:
- description: Google Colab provides internal APIs for managing notebook runtimes and kernels, including connecting to hosted runtimes, local runtimes, and custom GCE VM backends. The runtime API handles kernel life
  name: Colab Runtime and Kernel Management
  slug: colab-runtime-and-kernel-management
- description: The Colab Enterprise API on Google Cloud provides managed notebook runtimes integrated with Vertex AI. It enables creating and managing notebook execution schedules, runtime templates, and managed run
  name: Colab Enterprise API
  slug: colab-enterprise-api
- baseURL: https://colaboratory.googleapis.com
  baseurl_source: declared
  description: The Colab Operations API from Google Colab — 3 operation(s) for colab operations.
  name: Google Colab Colab Operations API
  slug: google-colab-operations-api
artifact_total: 20
collections:
- collection_type: open
  name: Google Colab Notebooks via Drive API
  slug: open-colab-drive
- collection_type: open
  name: Google Colab Notebooks via Drive Files API
  slug: open-google-colab-files-api
- collection_type: open
  name: Google Colab Notebooks via Drive Files Permissions API
  slug: open-google-colab-permissions-api
common:
- group: design
  href: https://artifacts.apis.io/google-colab/rules/google-colab-rules.yml
  title: ''
  type: Spectral
  url: rules/google-colab-rules.yml
- group: design
  href: https://artifacts.apis.io/google-colab/rules/google-colab-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/google-colab-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/google-colab/vocabulary/google-colab-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/google-colab-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/google-colab/data-model/google-colab-data-model.yml
  title: ''
  type: DataModel
  url: data-model/google-colab-data-model.yml
- group: build
  href: https://artifacts.apis.io/google-colab/cli/google-colab-cli.yml
  title: ''
  type: CLI
  url: cli/google-colab-cli.yml
- group: design
  href: https://artifacts.apis.io/google-colab/errors/google-colab-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/google-colab-problem-types.yml
- group: design
  href: https://artifacts.apis.io/google-colab/conformance/google-colab-conformance.yml
  title: ''
  type: Conformance
  url: conformance/google-colab-conformance.yml
- group: agent
  href: https://artifacts.apis.io/google-colab/llms/google-colab-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/google-colab-llms.txt
- group: agent
  href: https://artifacts.apis.io/google-colab/well-known/google-colab-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/google-colab-well-known.yml
- group: other
  href: https://artifacts.apis.io/google-colab/hosts/google-colab-hosts.yml
  title: ''
  type: Hosts
  url: hosts/google-colab-hosts.yml
- group: build
  href: https://artifacts.apis.io/google-colab/integrations/google-colab-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/google-colab-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/google-colab/packages/google-colab-packages.yml
  title: ''
  type: SDKs
  url: packages/google-colab-packages.yml
- group: build
  href: https://artifacts.apis.io/google-colab/packages/google-colab-packages.yml
  title: ''
  type: Packages
  url: packages/google-colab-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://accounts.google.com/ServiceLogin?hl=en-US&continue=https://myaccount.google.com/intro/security
- group: start
  title: ''
  type: Sandbox
  url: https://play.google.com/console/about/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://policies.google.com/privacy?hl=en&fg=1
- group: start
  title: ''
  type: Login
  url: https://accounts.google.com/v3/signin/identifier?continue=https://docs.google.com/&emr=1&followup=https://docs.google.com/&osid=1&passive=1209600&flowName=GlifWebSignIn&flowEntry=ServiceLogin&dsh=S1964969195:1794451878055006
- group: docs
  title: ''
  type: Documentation
  url: https://developers.google.com/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/google-colab/overview
- group: commercial
  href: https://artifacts.apis.io/google-colab/plans/google-colab-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/google-colab-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/google-colab/rate-limits/google-colab-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/google-colab-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/google-colab/finops/google-colab-finops.yml
  title: ''
  type: FinOps
  url: finops/google-colab-finops.yml
- group: company
  title: ''
  type: Website
  url: https://colab.research.google.com/
- group: agent
  href: https://artifacts.apis.io/google-colab/agentic-access/google-colab-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/google-colab-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/google-colab/security/google-colab-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/google-colab-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/google-colab/security/google-colab-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/google-colab-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/google-colab/authentication/google-colab-authentication.yml
  title: ''
  type: Authentication
  url: authentication/google-colab-authentication.yml
- group: auth
  href: https://artifacts.apis.io/google-colab/scopes/google-colab-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/google-colab-scopes.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/googlecolab
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/google-colab
- group: start
  title: ''
  type: GettingStarted
  url: https://colab.research.google.com/notebooks/welcome.ipynb
- group: commercial
  title: ''
  type: Pricing
  url: https://colab.research.google.com/signup
- group: auth
  title: ''
  type: Authentication
  url: https://developers.google.com/drive/api/guides/about-auth
- group: operate
  title: ''
  type: Support
  url: https://research.google.com/colaboratory/faq.html
- group: operate
  title: ''
  type: StatusPage
  url: https://status.cloud.google.com
- group: design
  href: https://artifacts.apis.io/google-colab/json-ld/google-colab-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/google-colab-context.jsonld
created: '2026-03-13'
description: Google Colab (Colaboratory) is a hosted Jupyter notebook environment that provides free access to computing resources including GPUs and TPUs, with APIs for managing notebooks, runtimes, and integration with Google Drive for collaborative data science and machine learning workflows.
finops:
- has_sources: true
  method: generated
  name: Google Colab Finops
  primary_unit: ''
  service_category: Notebook / ML Compute
  slug: google-colab-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/google-colab.png
json_schemas:
- name: ListOperationsResponse
  property_count: 2
  slug: google-colab-list-operations-response
- name: Google Colab Notebook
  property_count: 4
  slug: google-colab-notebook
- name: Operation
  property_count: 5
  slug: google-colab-operation
jsonld:
- class_count: 0
  name: Google Colab Context
  property_count: 4
  slug: google-colab-context
layout: provider
modified: '2026-05-19'
name: Google Colab
nav: Providers
network: true
overview: 'Google Colab is listed with 3 APIs on the [APIs.io](https://apis.io/) network, including Colab Operations API, and 2 more. Tagged areas include Collaboration, Data Science, Google Cloud, Jupyter, and Machine Learning.


  The Google Colab catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Google Colab''s developer surface includes CLI, sandbox, documentation, authentication, getting-started guide, pricing, support, and 29 more developer resources.'
plans:
- name: Google Colab Plans Pricing
  plan_count: 5
  slug: google-colab-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 7
  name: Google Colab Rate Limits
  slug: google-colab-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Google Colab — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: google-colab-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Google Colab API Rules
  rule_count: 57
  severity_counts:
    error: 55
    hint: 0
    info: 1
    warn: 1
  slug: google-colab-rules
scopes:
- name: Google Colab Scopes
  scope_count: 2
  slug: google-colab-scopes
  summary_line: 2 scopes · authorizationCode
score:
  band: strong
  composite: 56.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.99
      facet: regulatory
      mean: 15.1
      score: 35.0
      weight: 0.15
    base: 53.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.75
  coverage:
    artifact_dirs: 35
    catalog_earned: 65.8
    catalog_earned_first_party: 0.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 22.0
    contract_quality: 76.3
    developer_ergonomics: 64.7
    discoverability: 76.7
    operational_transparency: 35.7
  previous_composite: 56.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/google-colab/google-colab-2026-06-20T182152.png
security:
- kind: authentication
  name: Google Colab Authentication
  slug: google-colab-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Google Colab Domain Security
  slug: google-colab-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Google Colab Vulnerability Disclosure
  slug: google-colab-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: google-colab
tags:
- Collaboration
- Data Science
- Google Cloud
- Jupyter
- Machine Learning
- Notebooks
- Python
website: https://colab.research.google.com/
---
