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
    auth_clarity: false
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
    mcp_server: verified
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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 8.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Provides access to Naksha astrology calculations and data.
  name: Naksha API
  slug: naksha-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/naksha-social/mcp/naksha-social-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/naksha-social-hosted-mcp.yml
- group: design
  href: https://artifacts.apis.io/naksha-social/conformance/naksha-social-conformance.yml
  title: ''
  type: Conformance
  url: conformance/naksha-social-conformance.yml
- group: agent
  href: https://artifacts.apis.io/naksha-social/llms/naksha-social-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/naksha-social-llms.txt
- group: other
  href: https://artifacts.apis.io/naksha-social/hosts/naksha-social-hosts.yml
  title: ''
  type: Hosts
  url: hosts/naksha-social-hosts.yml
- group: other
  href: https://artifacts.apis.io/naksha-social/vendors/naksha-social-vendors.yml
  title: ''
  type: Vendors
  url: vendors/naksha-social-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://naksha.social/terms
- group: operate
  title: ''
  type: Support
  url: https://naksha.social/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://naksha.social/privacy
- group: start
  title: ''
  type: Login
  url: https://naksha.social/login
- group: auth
  href: https://artifacts.apis.io/naksha-social/security/naksha-social-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/naksha-social-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://naksha.social/
- group: docs
  title: ''
  type: Documentation
  url: https://naksha.social/guides
- group: commercial
  href: https://artifacts.apis.io/naksha-social/terms/naksha-social-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/naksha-social-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/naksha-social/privacy/naksha-social-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/naksha-social-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/naksha-social/eligibility/naksha-social-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/naksha-social-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/naksha-social/ai-preferences/naksha-social-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/naksha-social-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/naksha-social/data-license/naksha-social-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/naksha-social-data-license.yml
coverage:
  checked: '2026-10-30'
  detail: No OpenAPI, GraphQL, AsyncAPI, gRPC, or WSDL contracts were found on the provider's hosts.
  evidence:
  - status: 404
    url: https://api.naksha.social/openapi.json
  - status: 200
    url: https://naksha.social/guides
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-30'
description: Naksha is a Vedic astrology mobile application developed by Upsurge Labs, offering users personalized birth chart insights, daily guidance, compatibility analysis, and private AI conversations. The platform computes precise sidereal charts based on exact birth time and location, providing detailed interpretations of planetary positions, dasha periods, and transits. Users can explore their own chart, compare with others, and maintain privacy of their personal data. Naksha aims to blend ancient Vedic wisdom with modern technology for self‑knowledge and relationship insights.
layout: provider
modified: '2026-10-30'
name: naksha-social
nav: Providers
network: true
overview: 'naksha-social is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Astrology, Mobile App, Vedic, Personal Growth, and Compatibility.


  naksha-social''s developer surface includes support, documentation, and 15 more developer resources.'
random_paper: 30
score:
  band: emerging
  composite: 19.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 15.1
      score: 15.4
      weight: 0.15
    base: 19.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.88
  coverage:
    artifact_dirs: 15
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 63.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.9
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/naksha-social/naksha-social-2026-11-03T135949.png
security:
- kind: domain-security
  name: naksha-social Domain Security
  slug: naksha-social-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: naksha-social
tags:
- Astrology
- Mobile App
- Vedic
- Personal Growth
- Compatibility
website: https://naksha.social/
---
