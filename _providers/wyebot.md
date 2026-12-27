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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 16.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://your-cloud-name.wyebot.com
  baseurl_source: declared
  description: Wyebot API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-17); not the provider's own document.
  name: Wyebot API
  slug: wyebot-api
artifact_total: 6
common:
- group: design
  href: https://artifacts.apis.io/wyebot/rules/wyebot-rules.yml
  title: ''
  type: Spectral
  url: rules/wyebot-rules.yml
- group: design
  href: https://artifacts.apis.io/wyebot/json-ld/wyebot-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/wyebot-context.jsonld
- group: design
  href: https://artifacts.apis.io/wyebot/vocabulary/wyebot-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/wyebot-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/wyebot/data-model/wyebot-data-model.yml
  title: ''
  type: DataModel
  url: data-model/wyebot-data-model.yml
- group: auth
  href: https://artifacts.apis.io/wyebot/authentication/wyebot-authentication.yml
  title: ''
  type: Authentication
  url: authentication/wyebot-authentication.yml
- group: design
  href: https://artifacts.apis.io/wyebot/conformance/wyebot-conformance.yml
  title: ''
  type: Conformance
  url: conformance/wyebot-conformance.yml
- group: agent
  href: https://artifacts.apis.io/wyebot/llms/wyebot-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wyebot-llms.txt
- group: other
  href: https://artifacts.apis.io/wyebot/hosts/wyebot-hosts.yml
  title: ''
  type: Hosts
  url: hosts/wyebot-hosts.yml
- group: other
  href: https://artifacts.apis.io/wyebot/vendors/wyebot-vendors.yml
  title: ''
  type: Vendors
  url: vendors/wyebot-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://wyebot.com/terms-of-service/
- group: operate
  title: ''
  type: Support
  url: https://support.wyebot.com/
- group: start
  title: ''
  type: SignUp
  url: https://wyebot.com/register-partner-portal/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://wyebot.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://wyebot.com/news/
- group: start
  title: ''
  type: GettingStarted
  url: https://support.wyebot.com/en/getting-started
- group: auth
  href: https://artifacts.apis.io/wyebot/security/wyebot-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wyebot-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://wyebot.com/
created: '2026-12-17'
description: Wyebot provides AI‑powered Wi‑Fi optimization solutions for enterprises, education, manufacturing, healthcare and managed service providers. Their platform uses autonomous AI to monitor, diagnose and automatically resolve Wi‑Fi performance issues, reducing downtime, travel costs and support tickets. Wyebot’s sensor‑based architecture enables plug‑and‑play deployment across diverse environments, delivering real‑time analytics, synthetic testing and proactive alerts to keep networks running smoothly.
json_schemas:
- name: PostExternalApiOrgGetSensorsRequest
  property_count: 1
  slug: wyebot-post-external-api-org-get-sensors-request
jsonld:
- class_count: 1
  name: Wyebot Context
  property_count: 1
  slug: wyebot-context
layout: provider
modified: '2026-12-17'
name: Wyebot
nav: Providers
network: true
overview: 'Wyebot is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Wi‑Fi Optimization, Artificial Intelligence, Enterprise IT, Education, and Healthcare.


  The Wyebot catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Wyebot''s developer surface includes authentication, support, signup flow, getting-started guide, and 13 more developer resources.'
random_paper: 26
rules:
- authorship: generated
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: Wyebot API Rules
  rule_count: 37
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 1
  slug: wyebot-rules
score:
  band: thin
  composite: 28.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.51
      facet: regulatory
      mean: 12.1
      score: 15.5
      weight: 0.15
    base: 27.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.34
  coverage:
    artifact_dirs: 19
    catalog_earned: 51.2
    catalog_earned_first_party: 0.0
    catalog_gap: 63.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 35.6
    contract_quality: 21.2
    developer_ergonomics: 27.9
    discoverability: 71.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 28.3
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 15.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Wyebot Authentication
  slug: wyebot-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Wyebot Domain Security
  slug: wyebot-domain-security
  summary_line: TLSv1.3 · DMARC
slug: wyebot
tags:
- Wi‑Fi Optimization
- Artificial Intelligence
- Enterprise IT
- Education
- Healthcare
- Manufacturing
website: https://wyebot.com/
---
