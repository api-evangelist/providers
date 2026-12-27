---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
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
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: documented
    idempotency: na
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
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 23.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The Kb API from CorralData — 3 operation(s) for kb.
  name: CorralData Kb API
  slug: corraldata-kb-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/corraldata/plans/corraldata-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/corraldata-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/corraldata/rules/corraldata-rules.yml
  title: ''
  type: Spectral
  url: rules/corraldata-rules.yml
- group: auth
  href: https://artifacts.apis.io/corraldata/authentication/corraldata-authentication.yml
  title: ''
  type: Authentication
  url: authentication/corraldata-authentication.yml
- group: design
  href: https://artifacts.apis.io/corraldata/conformance/corraldata-conformance.yml
  title: ''
  type: Conformance
  url: conformance/corraldata-conformance.yml
- group: agent
  href: https://artifacts.apis.io/corraldata/llms/corraldata-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/corraldata-llms.txt
- group: agent
  href: https://artifacts.apis.io/corraldata/well-known/corraldata-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/corraldata-well-known.yml
- group: other
  href: https://artifacts.apis.io/corraldata/hosts/corraldata-hosts.yml
  title: ''
  type: Hosts
  url: hosts/corraldata-hosts.yml
- group: other
  href: https://artifacts.apis.io/corraldata/vendors/corraldata-vendors.yml
  title: ''
  type: Vendors
  url: vendors/corraldata-vendors.yml
- group: design
  title: ''
  type: Webhooks
  url: https://corraldata.com/integrations/webhooks/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://corraldata.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://corraldata.com/privacy/
- group: operate
  title: ''
  type: ChangeLog
  url: https://corraldata.com/changelog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/CorralData
- group: auth
  href: https://artifacts.apis.io/corraldata/security/corraldata-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/corraldata-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://corraldata.com/
- group: company
  title: ''
  type: Blog
  url: https://corraldata.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://corraldata.com/pricing/
- group: docs
  title: ''
  type: Documentation
  url: https://corraldata.com/platform/
- group: operate
  title: ''
  type: Support
  url: https://corraldata.com/guided-onboarding/
- group: auth
  href: https://artifacts.apis.io/corraldata/security/corraldata-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/corraldata-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://corraldata.com/
- group: company
  title: ''
  type: Blog
  url: https://corraldata.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://corraldata.com/pricing/
- group: docs
  title: ''
  type: Documentation
  url: https://corraldata.com/platform/
- group: operate
  title: ''
  type: Support
  url: https://corraldata.com/guided-onboarding/
- group: commercial
  href: https://artifacts.apis.io/corraldata/terms/corraldata-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/corraldata-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/corraldata/privacy/corraldata-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/corraldata-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/corraldata/eligibility/corraldata-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/corraldata-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/corraldata/ai-preferences/corraldata-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/corraldata-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/corraldata/data-license/corraldata-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/corraldata-data-license.yml
coverage:
  checked: '2026-10-11'
  detail: API host https://api.corraldata.com returned 404 for all OpenAPI discovery URLs
  evidence:
  - status: 404
    url: https://api.corraldata.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-11'
description: CorralData provides AI‑powered analytics platforms for healthcare brands, enabling unified data modeling, governance, and actionable insights across a wide range of reporting needs. Their solutions include data apps, reverse ETL, and integration with AI assistants like Claude, helping organizations turn raw data into strategic decisions while maintaining security and compliance.
image: https://corraldata.com/wp-content/uploads/2025/02/Facebook-Link-Share-Image-2.1-ratio-@2x.png
layout: provider
modified: '2026-10-11'
name: CorralData
nav: Providers
network: true
overview: 'CorralData is listed with 1 API on the [APIs.io](https://apis.io/) network: Kb API. Tagged areas include Company, Data, Analytics, Healthcare, and Artificial Intelligence.


  The CorralData catalog on APIs.io includes 1 Spectral governance ruleset.


  CorralData''s developer surface includes authentication, changelog, engineering blog, pricing, documentation, support, and 24 more developer resources.'
plans:
- name: CorralData Plans Pricing
  plan_count: 5
  slug: corraldata-plans-pricing
random_paper: 13
rules:
- authorship: generated
  effective_rule_count: 49
  extends:
  - spectral:oas
  name: CorralData API Rules
  rule_count: 8
  severity_counts:
    error: 6
    hint: 0
    info: 1
    warn: 1
  slug: corraldata-rules
score:
  band: thin
  composite: 35.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.45
      facet: regulatory
      mean: 12.1
      score: 15.1
      weight: 0.15
    base: 35.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.53
  coverage:
    artifact_dirs: 21
    catalog_earned: 48.5
    catalog_earned_first_party: 12.0
    catalog_gap: 66.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 31.8
    contract_quality: 10.6
    developer_ergonomics: 27.9
    discoverability: 64.3
    operational_transparency: 26.2
  previous_composite: 35.5
  provenance:
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 2
      marker_coverage: 100.0
      total: 2
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 15.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/corraldata/corraldata-2026-11-03T125350.png
security:
- kind: authentication
  name: CorralData Authentication
  slug: corraldata-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: CorralData Domain Security
  slug: corraldata-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: corraldata
tags:
- Company
- Data
- Analytics
- Healthcare
- Artificial Intelligence
- Platform
website: https://corraldata.com/
---
