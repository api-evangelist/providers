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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: Zluri Agentic Access
  operation_count: 13
  slug: zluri-agentic-access
  summary_line: 13 operations · 8 acting
api_count: 1
apis:
- baseURL: https://api-ext.zluri.com/v2
  baseurl_source: spec
  description: Upload snapshot and fact data within a sync session. Snapshot data represents current state, while fact data represents historical events. Data must be uploaded in paginated batches of up to 1000 reco
  name: Zluri Data Upload API
  slug: zluri-data-upload-api
- baseURL: https://api-ext.zluri.com/v2
  baseurl_source: spec
  description: Manage integration instances for syncing data with Zluri.
  name: Zluri Instances API
  slug: zluri-instances-api
- baseURL: https://api-ext.zluri.com/v2
  baseurl_source: spec
  description: Create and manage sync sessions for uploading data to Zluri. A sync must be created before uploading data, and finished after all data is uploaded.
  name: Zluri Syncs API
  slug: zluri-syncs-api
- baseURL: https://api-ext.zluri.com/v2
  baseurl_source: spec
  description: Manage webhooks for receiving real-time notifications from Zluri.
  name: Zluri Webhooks API
  slug: zluri-webhooks-api
artifact_total: 68
collections:
- collection_type: postman
  name: Zluri Data Upload API
  slug: postman-zluri-data-upload-api
- collection_type: postman
  name: Zluri Data Upload Instances API
  slug: postman-zluri-instances-api
- collection_type: postman
  name: Zluri Data Upload Syncs API
  slug: postman-zluri-syncs-api
- collection_type: postman
  name: Zluri Data Upload Webhooks API
  slug: postman-zluri-webhooks-api
- collection_type: open
  name: Zluri API
  slug: open-zluri-api
- collection_type: open
  name: Zluri Data Upload API
  slug: open-zluri-data-upload-api
- collection_type: open
  name: Zluri Data Upload Instances API
  slug: open-zluri-instances-api
- collection_type: open
  name: Zluri Data Upload Syncs API
  slug: open-zluri-syncs-api
- collection_type: open
  name: Zluri Data Upload Webhooks API
  slug: open-zluri-webhooks-api
common:
- group: commercial
  href: https://artifacts.apis.io/zluri/plans/zluri-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/zluri-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/zluri/rate-limits/zluri-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/zluri-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/zluri/finops/zluri-finops.yml
  title: ''
  type: FinOps
  url: finops/zluri-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.zluri.com/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/zluri/overview
- group: agent
  href: https://artifacts.apis.io/zluri/agentic-access/zluri-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/zluri-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/zluri/security/zluri-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/zluri-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/zluri/security/zluri-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/zluri-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/zluri/security/zluri-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zluri-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/zluri/authentication/zluri-authentication.yml
  title: ''
  type: Authentication
  url: authentication/zluri-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ZluriHQ
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/zluri
- group: other
  title: Customer Stories
  type: Customers
  url: https://www.zluri.com/case-studies
- group: auth
  title: Trust and Security
  type: Security
  url: https://www.zluri.com/security
- group: other
  title: ''
  type: Events
  url: https://www.zluri.com/events
- group: operate
  title: ''
  type: Contact
  url: https://www.zluri.com/contact-us
- group: company
  title: ''
  type: Blog
  url: https://www.zluri.com/blog?all=All
- group: other
  title: ''
  type: WhitePapers
  url: https://www.zluri.com/whitepapers
- group: learn
  title: ''
  type: Webinars
  url: https://www.zluri.com/webinars
- group: start
  title: ''
  type: Login
  url: https://support.zluri.com/support/login
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.zluri.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.zluri.com/policy/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.zluri.com/policy/privacy-policy
- group: design
  href: https://artifacts.apis.io/zluri/json-ld/zluri-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/zluri-context.jsonld
- group: design
  href: https://artifacts.apis.io/zluri/rules/zluri-spectral.yaml
  title: ''
  type: SpectralRules
  url: rules/zluri-spectral.yaml
- group: design
  href: https://artifacts.apis.io/zluri/vocabulary/zluri-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/zluri-vocabulary.yaml
- group: build
  title: ''
  type: Integrations
  url: https://www.zluri.com/integrations
- group: agent
  title: ''
  type: LlmsText
  url: https://developers.zluri.com/llms.txt
- group: commercial
  href: https://artifacts.apis.io/zluri/terms/zluri-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/zluri-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/zluri/privacy/zluri-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/zluri-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/zluri/compliance/zluri-compliance.yml
  title: ''
  type: Attestations
  url: compliance/zluri-compliance.yml
- group: other
  href: https://artifacts.apis.io/zluri/eligibility/zluri-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/zluri-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/zluri/ai-preferences/zluri-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/zluri-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/zluri/data-license/zluri-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/zluri-data-license.yml
created: '2025-07-15'
description: Zluri is a SaaS management and operations platform that helps organizations discover, govern, and optimize all their cloud applications. By connecting to SSO, finance, HR systems, and app APIs, it builds a unified system of record for SaaS usage, users, licenses, and spend. IT, finance, and procurement teams use Zluri to surface shadow IT, eliminate redundant or underused tools, rightsize licenses, and manage renewals and vendor relationships.
examples:
- key_count: 5
  name: Zluri Create Sync Example
  slug: zluri-create-sync-example
- key_count: 3
  name: Zluri Create Webhook Example
  slug: zluri-create-webhook-example
- key_count: 1
  name: Zluri List Instances Example
  slug: zluri-list-instances-example
- key_count: 3
  name: Zluri Upload Fact Data Example
  slug: zluri-upload-fact-data-example
- key_count: 3
  name: Zluri Upload Snapshot Data Example
  slug: zluri-upload-snapshot-data-example
features:
- name: SaaS Management
- name: Access Management
- name: Access Requests
- name: Access Reviews
- name: SOC 2
- name: ISO 27001
- name: HIPAA
- name: SOX ITGC
- name: PCI DSS
- name: User Activity Patterns
- name: Manage Renewals
- name: SaaS Discovery
- name: Security Policies
- name: Optimize Spends
- name: Smart Contracts
- name: Renewal Management
- name: Integrations
- name: Provisioning
- name: Deprovisioning
- name: Time Bound Access Controls
finops:
- has_sources: false
  method: generated
  name: Zluri Finops
  primary_unit: request
  service_category: API
  slug: zluri-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/zluri.png
json_schemas:
- name: Zluri API Error
  property_count: 2
  slug: error
- name: Zluri Fact Data Upload
  property_count: 3
  slug: fact-data-upload
- name: Zluri Integration Instance
  property_count: 6
  slug: instance
- name: Zluri Snapshot Data Upload
  property_count: 3
  slug: snapshot-data-upload
- name: Zluri Sync Session
  property_count: 5
  slug: sync
- name: Zluri Webhook
  property_count: 6
  slug: webhook
json_structures:
- name: Error Structure
  property_count: 2
  slug: error-structure
- name: Fact Data Upload Structure
  property_count: 3
  slug: fact-data-upload-structure
- name: Instance Structure
  property_count: 6
  slug: instance-structure
- name: Snapshot Data Upload Structure
  property_count: 3
  slug: snapshot-data-upload-structure
- name: Sync Structure
  property_count: 5
  slug: sync-structure
- name: Webhook Structure
  property_count: 6
  slug: webhook-structure
jsonld:
- class_count: 0
  name: Zluri Context
  property_count: 9
  slug: zluri-context
layout: provider
modified: '2026-05-19'
name: Zluri
nav: Providers
network: true
overview: 'Zluri publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Data Upload API, Instances API, Syncs API, and 1 more. Tagged areas include Identity and Access Management and SaaS Management.


  The Zluri catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Zluri''s developer surface includes authentication, engineering blog, and 32 more developer resources.'
plans:
- name: Zluri Plans Pricing
  plan_count: 3
  slug: zluri-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 5
  name: Zluri Rate Limits
  slug: zluri-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Zluri — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: zluri-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 48
  extends:
  - spectral:oas
  name: Zluri — spectral rules
  rule_count: 7
  severity_counts:
    error: 3
    hint: 0
    info: 0
    warn: 4
  slug: zluri-spectral
score:
  band: developing
  composite: 51.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.4
      facet: regulatory
      mean: 15.1
      score: 37.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.88
  coverage:
    artifact_dirs: 31
    catalog_earned: 56.0
    catalog_earned_first_party: 0.0
    catalog_gap: 59.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 27.3
    contract_quality: 75.7
    developer_ergonomics: 33.7
    discoverability: 55.4
    operational_transparency: 21.4
  previous_composite: 51.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 37.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/zluri/zluri-2026-08-17T130446.png
security:
- kind: authentication
  name: Zluri Authentication
  slug: zluri-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Zluri Domain Security
  slug: zluri-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Zluri Vulnerability Disclosure
  slug: zluri-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Zluri Trust Center
  slug: zluri-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS, HIPAA, GDPR
slug: zluri
tags:
- Identity and Access Management
- SaaS Management
use_cases:
- name: Identity Visibility
- name: Application Visibility
- name: Uncover Shadow IT
- name: Monitor AI Apps
- name: Identity Lifecycle Management
- name: Access Requests
- name: Access Reviews
website: https://www.zluri.com/
---
