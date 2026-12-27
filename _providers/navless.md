---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 31.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Navless API as documented publicly: 1 operations. Contract generated from the documentation by API Evangelist (2026-10-22); not the provider''s own document.'
  name: Navless API
  slug: navless-api
artifact_total: 5
asyncapis:
- description: ''
  name: Navless Webhooks
  slug: navless-webhooks
common:
- group: design
  href: https://artifacts.apis.io/navless/rules/navless-rules.yml
  title: ''
  type: Spectral
  url: rules/navless-rules.yml
- group: design
  href: https://artifacts.apis.io/navless/vocabulary/navless-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/navless-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/navless/asyncapi/navless-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/navless-webhooks.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.navless.ai/
- group: design
  href: https://artifacts.apis.io/navless/conformance/navless-conformance.yml
  title: ''
  type: Conformance
  url: conformance/navless-conformance.yml
- group: agent
  href: https://artifacts.apis.io/navless/llms/navless-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/navless-llms.txt
- group: agent
  href: https://artifacts.apis.io/navless/well-known/navless-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/navless-well-known.yml
- group: other
  href: https://artifacts.apis.io/navless/hosts/navless-hosts.yml
  title: ''
  type: Hosts
  url: hosts/navless-hosts.yml
- group: other
  href: https://artifacts.apis.io/navless/vendors/navless-vendors.yml
  title: ''
  type: Vendors
  url: vendors/navless-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://navless.ai/terms-of-service
- group: start
  title: ''
  type: SignUp
  url: https://auth.navless.ai/sign-up?redirect_uri=https%3A%2F%2Fapp.navless.ai%2Fapi%2Fv3%2Fauth%2Fcallback&authorization_session_id=01M5GSBH6Y0WKB8P9KX6NR72G7
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://navless.ai/privacy-policy
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.navless.ai/integrations/map-crm-integrations/hubspot/hubspot-reporting-setup
- group: docs
  title: ''
  type: Documentation
  url: https://docs.navless.ai/
- group: auth
  href: https://artifacts.apis.io/navless/security/navless-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/navless-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/navless/security/navless-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/navless-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://navless.ai
- group: commercial
  href: https://artifacts.apis.io/navless/terms/navless-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/navless-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/navless/privacy/navless-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/navless-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/navless/eligibility/navless-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/navless-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/navless/ai-preferences/navless-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/navless-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/navless/data-license/navless-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/navless-data-license.yml
created: '2026-10-21'
description: Navless provides a platform for managing and securing network devices across enterprises. The solution offers automated configuration, compliance monitoring, and real‑time threat detection for routers, switches, firewalls, and IoT endpoints. Backed by Bonfire Ventures, Navless aims to simplify network operations while enhancing security posture, delivering scalable, cloud‑native tools for modern IT teams.
image: https://navless.ai/__l5e/assets-v1/42b838c1-0127-4178-9451-752068ac0a92/navless-logo.png
layout: provider
modified: '2026-10-21'
name: Navless
nav: Providers
network: true
overview: 'Navless is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Networks, Security, Automation, Cloud, and Enterprise.


  The Navless catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Navless'' developer surface includes signup flow, getting-started guide, documentation, and 19 more developer resources.'
random_paper: 4
rules:
- authorship: generated
  effective_rule_count: 50
  extends:
  - spectral:oas
  name: Navless API Rules
  rule_count: 9
  severity_counts:
    error: 7
    hint: 0
    info: 1
    warn: 1
  slug: navless-rules
score:
  band: thin
  composite: 30.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.39
      facet: regulatory
      mean: 15.1
      score: 24.4
      weight: 0.15
    base: 29.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.84
  coverage:
    artifact_dirs: 20
    catalog_earned: 37.8
    catalog_earned_first_party: 0.0
    catalog_gap: 77.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 35.6
    contract_quality: 18.8
    developer_ergonomics: 20.9
    discoverability: 64.3
    operational_transparency: 7.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 30.8
  provenance:
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/navless/navless-2026-11-03T140035.png
security:
- kind: domain-security
  name: Navless Domain Security
  slug: navless-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Navless Trust Center
  slug: navless-trust-center
  summary_line: SOC 2
slug: navless
tags:
- Networks
- Security
- Automation
- Cloud
- Enterprise
- Company
website: https://navless.ai
---
