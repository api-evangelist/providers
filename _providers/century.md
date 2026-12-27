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
  band: agent-aware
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
    dynamic_client_registration: true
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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/century/well-known/century-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/century-well-known.yml
- group: other
  href: https://artifacts.apis.io/century/hosts/century-hosts.yml
  title: ''
  type: Hosts
  url: hosts/century-hosts.yml
- group: other
  href: https://artifacts.apis.io/century/vendors/century-vendors.yml
  title: ''
  type: Vendors
  url: vendors/century-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://centuryaluminum.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://centuryaluminum.com/privacy-policy/
- group: auth
  href: https://artifacts.apis.io/century/security/century-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/century-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://centuryaluminum.com
- group: commercial
  href: https://artifacts.apis.io/century/terms/century-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/century-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/century/privacy/century-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/century-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/century/eligibility/century-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/century-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/century/ai-preferences/century-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/century-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/century/data-license/century-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/century-data-license.yml
coverage:
  checked: '2026-10-07'
  detail: No public developer program or API documentation was found on the company's website.
  evidence:
  - status: 200
    url: https://centuryaluminum.com
  reason: no-developer-program
  state: none
created: '2026-10-07'
description: Century Aluminum produces and sells alumina and primary aluminum. It supplies these metals to the automotive, aerospace, defense, and consumer‑goods sectors. The company operates vertically integrated facilities, including a bauxite mine, alumina refinery, anode plant, and smelters in the United States, Jamaica, Iceland, and the Netherlands. Its products are positioned as critical metals for modern life and national security.
image: https://centuryaluminum.com/wp-content/uploads/2026/02/2026_Century-Aluminum_SebreeKY_Proof_180.webp
layout: provider
modified: '2026-10-07'
name: Century
nav: Providers
network: true
overview: Century is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Aluminum, Manufacturing, Metals, and Public Company.
random_paper: 18
score:
  band: emerging
  composite: 11.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 11.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.22
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 11.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/century/century-2026-11-03T123701.png
security:
- kind: domain-security
  name: Century Domain Security
  slug: century-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: century
tags:
- Company
- Aluminum
- Manufacturing
- Metals
- Public Company
website: https://centuryaluminum.com
---
