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
  band: human-only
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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/evolutioniq/security/evolutioniq-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/evolutioniq-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://evolutioniq.com
- group: company
  title: ''
  type: Blog
  url: https://evolutioniq.com/resources
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://evolutioniq.com/legal/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/evolution-iq/
- group: other
  href: https://artifacts.apis.io/evolutioniq/privacy/evolutioniq-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/evolutioniq-privacy-policy.yml
created: '2026-07-17'
description: EvolutionIQ is an AI-native insurance technology company providing claims guidance software for the insurance industry. Its platform surfaces claim-specific, actionable guidance to help claims professionals resolve complex cases, spanning Auto Casualty, Group & Individual Disability, Workers' Compensation, and Income Protection lines of business, plus Medhub, which converts unstructured medical records into claim-specific insights. Backed by First Round Capital and ICONIQ Capital, the company reports outcomes such as a 5-10 point reduction in combined ratio and 20%+ improvement in handling capacity. EvolutionIQ operates as a B2B enterprise vendor and does not publish a public developer API, SDKs, or API documentation; this profile captures its identity and public-surface security posture for the API Evangelist network.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/evolutioniq.png
layout: provider
modified: '2026-07-19'
name: EvolutionIQ
nav: Providers
network: true
overview: 'EvolutionIQ is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Insurance, Insurtech, and Claims.


  EvolutionIQ''s developer surface includes engineering blog and 5 more developer resources.'
random_paper: 15
score:
  band: minimal
  composite: 6.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.61
      facet: regulatory
      mean: 16.6
      score: 5.9
      weight: 0.15
    base: 7.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.24
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 6.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/evolutioniq/evolutioniq-2026-07-25T213808.png
security:
- kind: domain-security
  name: EvolutionIQ Domain Security
  slug: evolutioniq-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: evolutioniq
tags:
- Company
- Artificial Intelligence
- Insurance
- Insurtech
- Claims
- Machine Learning
- Health
website: https://evolutioniq.com
---
