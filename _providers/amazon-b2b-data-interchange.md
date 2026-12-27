---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: derived
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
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
  score: 32.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 20
  human_in_the_loop: 0
  name: Amazon B2B Data Interchange Agentic Access
  operation_count: 30
  slug: amazon-b2b-data-interchange-agentic-access
  summary_line: 30 operations · 20 acting
api_count: 6
apis:
- baseURL: https://b2bi.us-east-1.amazonaws.com
  baseurl_source: declared
  description: Manage EDI transformation capabilities
  name: Amazon B2B Data Interchange Capabilities API
  phrasing_intents:
  - id: CreateCapability
    intent: Create an EDI trading capability
    question: How do I create a capability that turns incoming EDI documents into JSON or XML?
  - id: GetCapability
    intent: Get a trading capability
    question: What configuration does a particular capability use?
  - id: UpdateCapability
    intent: Update a trading capability
    question: Can I rename an existing capability?
  - id: DeleteCapability
    intent: Delete a trading capability
    question: How do I delete a capability I no longer need?
  - id: ListCapabilities
    intent: List trading capabilities
    question: Which EDI capabilities exist on my account?
  phrasing_ops: 5
  slug: amazon-b2b-data-interchange-capabilities-api
- baseURL: https://b2bi.us-east-1.amazonaws.com
  baseurl_source: declared
  description: Manage partnerships between customers and trading partners
  name: Amazon B2B Data Interchange Partnerships API
  phrasing_intents:
  - id: CreatePartnership
    intent: Create a B2B data interchange partnership
    question: How do I connect my profile to a trading partner for B2B data interchange?
  - id: GetPartnership
    intent: Get a B2B data interchange partnership
    question: What profile and capabilities are linked to a partnership?
  - id: UpdatePartnership
    intent: Update a B2B data interchange partnership
    question: Can I change the capabilities on an existing partnership?
  - id: DeletePartnership
    intent: Delete a B2B data interchange partnership
    question: How do I remove a partnership with a trading partner?
  - id: ListPartnerships
    intent: List B2B data interchange partnerships
    question: Which partnerships exist on my account?
  phrasing_ops: 5
  slug: amazon-b2b-data-interchange-partnerships-api
- baseURL: https://b2bi.us-east-1.amazonaws.com
  baseurl_source: declared
  description: Manage customer profiles representing private networks
  name: Amazon B2B Data Interchange Profiles API
  phrasing_intents:
  - id: CreateProfile
    intent: Create a B2B data interchange profile
    question: How do I create a private network profile for B2B data interchange?
  - id: GetProfile
    intent: Get a B2B data interchange profile
    question: What are the details of a B2B data interchange profile?
  - id: UpdateProfile
    intent: Update a B2B data interchange profile
    question: Can I change the email on an existing B2B profile?
  - id: DeleteProfile
    intent: Delete a B2B data interchange profile
    question: How do I delete a B2B profile?
  - id: ListProfiles
    intent: List B2B data interchange profiles
    question: Which B2B profiles exist on my account?
  phrasing_ops: 5
  slug: amazon-b2b-data-interchange-profiles-api
- baseURL: https://b2bi.us-east-1.amazonaws.com
  baseurl_source: declared
  description: Manage resource tags
  name: Amazon B2B Data Interchange Tags API
  phrasing_intents:
  - id: ListTagsForResource
    intent: List tags on a B2B Data Interchange resource
    question: Which tags are attached to a capability, partnership or profile ARN?
  - id: TagResource
    intent: Tag a B2B Data Interchange resource
    question: How do I attach a key-value tag to a capability or profile?
  - id: UntagResource
    intent: Remove tags from a B2B Data Interchange resource
    question: How do I remove a tag from a capability or profile?
  phrasing_ops: 3
  slug: amazon-b2b-data-interchange-tags-api
- baseURL: https://b2bi.us-east-1.amazonaws.com
  baseurl_source: declared
  description: Test and validate mappings, parsing, and conversions
  name: Amazon B2B Data Interchange Testing API
  slug: amazon-b2b-data-interchange-testing-api
- baseURL: https://b2bi.us-east-1.amazonaws.com
  baseurl_source: declared
  description: Manage EDI transformers for document conversion
  name: Amazon B2B Data Interchange Transformers API
  phrasing_intents:
  - id: CreateTransformer
    intent: Create an EDI transformer
    question: How do I create a transformer that turns EDI files into JSON or XML?
  - id: GetTransformer
    intent: Get an EDI transformer
    question: What mapping template and sample document does a given transformer use?
  - id: UpdateTransformer
    intent: Update an EDI transformer
    question: Can I rename an existing transformer or change its status?
  - id: DeleteTransformer
    intent: Delete an EDI transformer
    question: How do I delete a transformer I no longer use?
  - id: ListTransformers
    intent: List EDI transformers
    question: Which transformers are available for parsing EDI files?
  - id: GetTransformerJob
    intent: Get an EDI transformer run
    question: Did my EDI transformer job succeed, and where are the output files?
  - id: StartTransformerJob
    intent: Run an EDI transformer job
    question: How do I parse an EDI file into JSON or XML with a transformer?
  phrasing_ops: 7
  slug: amazon-b2b-data-interchange-transformers-api
artifact_total: 35
collections:
- collection_type: open
  name: AWS B2B Data Interchange Capabilities API
  slug: open-amazon-b2b-data-interchange-capabilities-api
- collection_type: open
  name: AWS B2B Data Interchange Capabilities Partnerships API
  slug: open-amazon-b2b-data-interchange-partnerships-api
- collection_type: open
  name: AWS B2B Data Interchange Capabilities Profiles API
  slug: open-amazon-b2b-data-interchange-profiles-api
- collection_type: open
  name: AWS B2B Data Interchange Capabilities Tags API
  slug: open-amazon-b2b-data-interchange-tags-api
- collection_type: open
  name: AWS B2B Data Interchange Capabilities Testing API
  slug: open-amazon-b2b-data-interchange-testing-api
- collection_type: open
  name: AWS B2B Data Interchange Capabilities Transformers API
  slug: open-amazon-b2b-data-interchange-transformers-api
common:
- group: commercial
  href: https://artifacts.apis.io/amazon-b2b-data-interchange/finops/amazon-b2b-data-interchange-finops.yml
  title: ''
  type: FinOps
  url: finops/amazon-b2b-data-interchange-finops.yml
- group: operate
  href: https://artifacts.apis.io/amazon-b2b-data-interchange/rate-limits/amazon-b2b-data-interchange-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/amazon-b2b-data-interchange-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/amazon-b2b-data-interchange/rules/amazon-b2b-data-interchange-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-b2b-data-interchange-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-b2b-data-interchange/rules/amazon-b2b-data-interchange-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-b2b-data-interchange-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-b2b-data-interchange/json-ld/amazon-b2b-data-interchange-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/amazon-b2b-data-interchange-context.jsonld
- group: design
  href: https://artifacts.apis.io/amazon-b2b-data-interchange/vocabulary/amazon-b2b-data-interchange-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-b2b-data-interchange-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/amazon-b2b-data-interchange/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/amazon-b2b-data-interchange/data-model/amazon-b2b-data-interchange-data-model.yml
  title: ''
  type: DataModel
  url: data-model/amazon-b2b-data-interchange-data-model.yml
- group: build
  href: https://artifacts.apis.io/amazon-b2b-data-interchange/cli/amazon-b2b-data-interchange-cli.yml
  title: ''
  type: CLI
  url: cli/amazon-b2b-data-interchange-cli.yml
- group: operate
  href: https://artifacts.apis.io/amazon-b2b-data-interchange/changelog/amazon-b2b-data-interchange-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/amazon-b2b-data-interchange-changelog.yml
- group: design
  href: https://artifacts.apis.io/amazon-b2b-data-interchange/conventions/amazon-b2b-data-interchange-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/amazon-b2b-data-interchange-conventions.yml
- group: design
  href: https://artifacts.apis.io/amazon-b2b-data-interchange/conventions/amazon-b2b-data-interchange-conventions.yml
  title: ''
  type: Conventions
  url: conventions/amazon-b2b-data-interchange-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://aws.amazon.com/compliance/
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.aws.amazon.com/sdkref/latest/guide/overview.html
- group: operate
  title: ''
  type: StatusPage
  url: https://health.aws.amazon.com/health/status
- group: other
  href: https://artifacts.apis.io/amazon-b2b-data-interchange/hosts/amazon-b2b-data-interchange-hosts.yml
  title: ''
  type: Hosts
  url: hosts/amazon-b2b-data-interchange-hosts.yml
- group: other
  href: https://artifacts.apis.io/amazon-b2b-data-interchange/vendors/amazon-b2b-data-interchange-vendors.yml
  title: ''
  type: Vendors
  url: vendors/amazon-b2b-data-interchange-vendors.yml
- group: build
  href: https://artifacts.apis.io/amazon-b2b-data-interchange/packages/amazon-b2b-data-interchange-packages.yml
  title: ''
  type: SDKs
  url: packages/amazon-b2b-data-interchange-packages.yml
- group: operate
  title: ''
  type: Support
  url: https://console.aws.amazon.com/support/home/?nc1=f_dr
- group: start
  title: ''
  type: SignUp
  url: https://signin.aws.amazon.com/signup?request_type=builderId
- group: auth
  title: ''
  type: Security
  url: https://aws.amazon.com/security/?nc2=h_dsc_aa_sec
- group: start
  title: ''
  type: Sandbox
  url: https://console.aws.amazon.com/console/home/?nc2=h_si&src=header-signin
- group: company
  title: ''
  type: Newsroom
  url: https://aws.amazon.com/media/?nc2=h_sol_ind_med
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.aws.amazon.com/AmazonRDS/latest/gettingstartedguide/what-is-rds
- group: docs
  title: ''
  type: Documentation
  url: https://developer.amazon.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aws
- group: auth
  href: https://artifacts.apis.io/amazon-b2b-data-interchange/security/amazon-b2b-data-interchange-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/amazon-b2b-data-interchange-trust-center.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-b2b-data-interchange/plans/amazon-b2b-data-interchange-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/amazon-b2b-data-interchange-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://aws.amazon.com/b2b-data-interchange/
- group: agent
  href: https://artifacts.apis.io/amazon-b2b-data-interchange/mcp/amazon-b2b-data-interchange-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/amazon-b2b-data-interchange-mcp.yml
- group: other
  href: https://artifacts.apis.io/amazon-b2b-data-interchange/overlays/amazon-b2b-data-interchange-aws-b2b-data-interchange-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/amazon-b2b-data-interchange-aws-b2b-data-interchange-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/amazon-b2b-data-interchange/agentic-access/amazon-b2b-data-interchange-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/amazon-b2b-data-interchange-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/amazon-b2b-data-interchange/security/amazon-b2b-data-interchange-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/amazon-b2b-data-interchange-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/amazon-b2b-data-interchange/security/amazon-b2b-data-interchange-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amazon-b2b-data-interchange-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/amazon-b2b-data-interchange/authentication/amazon-b2b-data-interchange-authentication.yml
  title: ''
  type: Authentication
  url: authentication/amazon-b2b-data-interchange-authentication.yml
- group: build
  href: https://artifacts.apis.io/amazon-b2b-data-interchange/packages/amazon-b2b-data-interchange-packages.yml
  title: ''
  type: Packages
  url: packages/amazon-b2b-data-interchange-packages.yml
- group: agent
  href: https://artifacts.apis.io/amazon-b2b-data-interchange/well-known/amazon-b2b-data-interchange-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amazon-b2b-data-interchange-well-known.yml
- group: agent
  href: https://artifacts.apis.io/amazon-b2b-data-interchange/llms/amazon-b2b-data-interchange-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amazon-b2b-data-interchange-llms.txt
- group: build
  title: ''
  type: CLI
  url: https://docs.aws.amazon.com/cli/latest/reference/b2bi/
- group: build
  title: ''
  type: SDK
  url: https://github.com/aws/aws-sdk-js-v3/tree/main/clients/client-b2bi
- group: build
  title: ''
  type: SDK
  url: https://pkg.go.dev/github.com/aws/aws-sdk-go-v2/service/b2bi
- group: build
  title: ''
  type: SDK
  url: https://docs.rs/aws-sdk-b2bi
- group: build
  title: ''
  type: Examples
  url: https://github.com/aws-samples/aws-b2b-data-interchange-toolkit
- group: other
  title: ''
  type: CloudFormation
  url: https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/AWS_B2BI.html
- group: commercial
  title: ''
  type: Pricing
  url: https://aws.amazon.com/b2b-data-interchange/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aws.amazon.com/service-terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aws.amazon.com/privacy/
- group: commercial
  href: https://artifacts.apis.io/amazon-b2b-data-interchange/terms/amazon-b2b-data-interchange-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/amazon-b2b-data-interchange-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/amazon-b2b-data-interchange/privacy/amazon-b2b-data-interchange-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/amazon-b2b-data-interchange-privacy-policy.yml
created: '2026-03-16'
description: AWS B2B Data Interchange is a fully managed service that automates the transformation and exchange of electronic data interchange (EDI) documents at cloud scale. It enables businesses to onboard trading partners, transform X12 EDI documents to and from JSON or XML, and manage capabilities, profiles, and partnerships with pay-as-you-go pricing. The service supports supply chain, healthcare, and financial services workflows and leverages Amazon Bedrock for AI-assisted mapping generation.
examples:
- key_count: 2
  name: Create Capability Example
  slug: create-capability-example
- key_count: 2
  name: Create Partnership Example
  slug: create-partnership-example
- key_count: 2
  name: Create Profile Example
  slug: create-profile-example
- key_count: 2
  name: Create Transformer Example
  slug: create-transformer-example
- key_count: 2
  name: Generate Mapping Example
  slug: generate-mapping-example
finops:
- has_sources: true
  method: derived
  name: Amazon B2B Data Interchange Finops
  primary_unit: partnership
  service_category: ''
  slug: amazon-b2b-data-interchange-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/amazon-b2b-data-interchange.png
json_schemas:
- name: Partnership
  property_count: 10
  slug: partnership
- name: Profile
  property_count: 10
  slug: profile
- name: Transformer
  property_count: 9
  slug: transformer
json_structures:
- name: B2Bi Resource Structure
  property_count: 0
  slug: b2bi-resource-structure
jsonld:
- class_count: 103
  name: Amazon B2B Data Interchange Context
  property_count: 135
  slug: amazon-b2b-data-interchange-context
- class_count: 36
  name: context Context
  property_count: 2
  slug: context
layout: provider
modified: '2026-09-16'
name: Amazon B2B Data Interchange
nav: Providers
network: true
overview: 'Amazon B2B Data Interchange is listed with 6 APIs on the [APIs.io](https://apis.io/) network, including Capabilities API, Partnerships API, Profiles API, and 3 more. Tagged areas include EDI, B2B, Data Interchange, Supply Chain, and Healthcare.


  The Amazon B2B Data Interchange catalog on APIs.io includes 2 JSON-LD contexts and 2 Spectral governance rulesets.


  Amazon B2B Data Interchange''s developer surface includes CLI, changelog, support, signup flow, sandbox, getting-started guide, documentation, and 42 more developer resources.'
plans:
- name: Amazon B2B Data Interchange Plans Pricing
  plan_count: 2
  slug: amazon-b2b-data-interchange-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 6
  name: Amazon B2B Data Interchange Rate Limits
  slug: amazon-b2b-data-interchange-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Amazon B2B Data Interchange — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: amazon-b2b-data-interchange-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: Amazon B2B Data Interchange API Rules
  rule_count: 68
  severity_counts:
    error: 63
    hint: 0
    info: 1
    warn: 4
  slug: amazon-b2b-data-interchange-rules
score:
  band: exemplar
  composite: 74.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.49
      facet: regulatory
      mean: 12.1
      score: 28.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 72.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 74.56
  coverage:
    artifact_dirs: 43
    catalog_earned: 87.5
    catalog_earned_first_party: 20.0
    catalog_gap: 27.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 80.9
    contract_governance: 18.2
    contract_quality: 87.4
    developer_ergonomics: 71.5
    discoverability: 80.4
    operational_transparency: 78.6
  previous_composite: 74.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 6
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
    score: 28.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/amazon-b2b-data-interchange/amazon-b2b-data-interchange-2026-07-25T195932.png
security:
- kind: authentication
  name: Amazon B2B Data Interchange Authentication
  slug: amazon-b2b-data-interchange-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Amazon B2B Data Interchange Domain Security
  slug: amazon-b2b-data-interchange-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Amazon B2B Data Interchange Vulnerability Disclosure
  slug: amazon-b2b-data-interchange-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Amazon B2B Data Interchange Trust Center
  slug: amazon-b2b-data-interchange-trust-center
  summary_line: PCI DSS, HIPAA, FedRAMP, GDPR, FIPS 140
skill_count: 2
skills:
- name: onboard-trading-partner
  slug: amazon-b2b-data-interchange-onboard-trading-partner
  url: https://artifacts.apis.io/amazon-b2b-data-interchange/skills/amazon-b2b-data-interchange-onboard-trading-partner.md
- name: transform-edi
  slug: amazon-b2b-data-interchange-transform-edi
  url: https://artifacts.apis.io/amazon-b2b-data-interchange/skills/amazon-b2b-data-interchange-transform-edi.md
slug: amazon-b2b-data-interchange
tags:
- EDI
- B2B
- Data Interchange
- Supply Chain
- Healthcare
- Financial Services
- Amazon Web Services
website: https://aws.amazon.com/b2b-data-interchange/
---
