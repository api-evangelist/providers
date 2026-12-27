---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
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
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 24.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Spin.AI Agentic Access
  operation_count: 3
  slug: spin-ai-agentic-access
  summary_line: 3 operations · 2 acting
api_count: 1
apis:
- baseURL: https://apg-1.spin.ai
  baseurl_source: spec
  description: Entity management operations for reading, filtering, and updating the backup status of Google Workspace, Microsoft 365, and Salesforce entities such as users, groups, and shared drives
  name: Spin.AI Entities API
  phrasing_intents:
  - id: getAllEntities
    intent: List all backed-up users and groups
    question: Which users, groups and shared drives are currently managed by SpinOne backup?
  - id: filterEntities
    intent: Find backup entities matching criteria
    question: How do I find all users whose backup is disabled?
  - id: updateEntityStatus
    intent: Change the backup status of entities
    question: How do I stop backing up a user's data?
  phrasing_ops: 3
  slug: spin-ai-entities-api
artifact_total: 20
collections:
- collection_type: postman
  name: Spin.AI SpinOne Entities API
  slug: postman-spin-ai-entities-api
- collection_type: open
  name: Spin.AI SpinOne Entities API
  slug: open-spin-ai-entities-api
- collection_type: open
  name: Spin.AI SpinOne API
  slug: open-spin-ai
common:
- group: commercial
  href: https://artifacts.apis.io/spin-ai/plans/spin-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/spin-ai-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/spin-ai/rate-limits/spin-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/spin-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/spin-ai/finops/spin-ai-finops.yml
  title: ''
  type: FinOps
  url: finops/spin-ai-finops.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/spinai/overview
- group: agent
  href: https://artifacts.apis.io/spin-ai/agentic-access/spin-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/spin-ai-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/spin-ai/security/spin-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/spin-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/spin-ai/security/spin-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/spin-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/spin-ai/security/spin-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/spin-ai-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/spin-ai/authentication/spin-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/spin-ai-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.spin.ai
- group: docs
  title: ''
  type: Documentation
  url: https://spin.ai/help/
- group: start
  title: ''
  type: Portal
  url: https://spin.ai/help/gworkspace-administration/setting-up-public-api
- group: build
  title: ''
  type: Integrations
  url: https://spin.ai/integrations/
- group: operate
  title: ''
  type: Support
  url: https://spin.ai/support/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://spin.ai/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://spin.ai/privacy-policy/
- group: company
  title: ''
  type: Blog
  url: https://spin.ai/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://spin.ai/blog/feed/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/spin-ai/
- group: docs
  href: https://artifacts.apis.io/spin-ai/openapi/_original/spin-ai-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/spin-ai-openapi.yml
- group: design
  href: https://artifacts.apis.io/spin-ai/rules/spin-ai-rules.yml
  title: ''
  type: SpectralRules
  url: rules/spin-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/spin-ai/vocabulary/spin-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/spin-ai-vocabulary.yml
- group: agent
  title: ''
  type: LlmsText
  url: https://spin.ai/llms.txt
- group: commercial
  href: https://artifacts.apis.io/spin-ai/terms/spin-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/spin-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/spin-ai/privacy/spin-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/spin-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/spin-ai/compliance/spin-ai-compliance.yml
  title: ''
  type: Attestations
  url: compliance/spin-ai-compliance.yml
- group: other
  href: https://artifacts.apis.io/spin-ai/eligibility/spin-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/spin-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/spin-ai/ai-preferences/spin-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/spin-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/spin-ai/data-license/spin-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/spin-ai-data-license.yml
created: '2026-03-27'
description: Spin.AI is a SaaS security platform providing data protection, ransomware detection, and compliance management for cloud applications including Google Workspace, Microsoft 365, Salesforce, and Slack. The SpinOne Public API enables programmatic integration for managing backup entity lifecycle across enterprise SaaS environments.
examples:
- key_count: 2
  name: Spin.AI Get All Entities Example
  slug: spin-ai-get-all-entities-example
- key_count: 2
  name: Spin.AI Update Entity Status Example
  slug: spin-ai-update-entity-status-example
finops:
- has_sources: true
  method: derived
  name: Spin.AI Finops
  primary_unit: user
  service_category: ''
  slug: spin-ai-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/spin-ai.png
json_schemas:
- name: Spin.AI Backup Entity
  property_count: 11
  slug: spin-ai-entity
json_structures:
- name: Spin.AI Entity Structure
  property_count: 0
  slug: spin-ai-entity-structure
jsonld:
- class_count: 3
  name: Spin Ai Context
  property_count: 10
  slug: spin-ai-context
layout: provider
modified: '2026-05-19'
name: Spin.AI
nav: Providers
network: true
overview: 'Spin.AI publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Entities API. Tagged areas include Backup, Compliance, Data Protection, Ransomware, and SaaS Security.


  The Spin.AI catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Spin.AI''s developer surface includes authentication, documentation, developer portal, support, engineering blog, and 24 more developer resources.'
plans:
- name: Spin.AI Plans Pricing
  plan_count: 8
  slug: spin-ai-plans-pricing
- name: Spin.AI Price Estimates
  plan_count: 0
  slug: spin-ai-price-estimates
random_paper: 9
rate_limits:
- limit_count: 5
  name: Spin.AI Rate Limits
  slug: spin-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Spin.AI — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: spin-ai-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 49
  extends:
  - spectral:oas
  name: Spin.AI API Rules
  rule_count: 8
  severity_counts:
    error: 3
    hint: 0
    info: 0
    warn: 5
  slug: spin-ai-rules
score:
  band: developing
  composite: 52.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.08
      facet: regulatory
      mean: 15.1
      score: 35.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.8
  coverage:
    artifact_dirs: 33
    catalog_earned: 67.0
    catalog_earned_first_party: 12.0
    catalog_gap: 48.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 27.3
    contract_quality: 63.9
    developer_ergonomics: 38.4
    discoverability: 64.3
    operational_transparency: 16.7
  previous_composite: 52.8
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/spin-ai/spin-ai-2026-06-20T194315.png
security:
- kind: authentication
  name: Spin.AI Authentication
  slug: spin-ai-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Spin.AI Domain Security
  slug: spin-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Spin.AI Vulnerability Disclosure
  slug: spin-ai-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Spin.AI Trust Center
  slug: spin-ai-trust-center
  summary_line: SOC 2, PCI DSS, HIPAA, GDPR
slug: spin-ai
tags:
- Backup
- Compliance
- Data Protection
- Ransomware
- SaaS Security
website: https://www.spin.ai
---
