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
  href: https://artifacts.apis.io/affirmed/security/affirmed-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/affirmed-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.affirmednetworks.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://privacy.microsoft.com/en-us/privacystatement
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.microsoft.com/en-us/legal/terms-of-use
- group: company
  title: ''
  type: Blog
  url: https://www.affirmednetworks.com/category/press-release/
created: '2026-07-17'
description: Affirmed Networks is a mobile networking company founded in 2010 (Andover, Massachusetts) that pioneered fully virtualized, cloud-native mobile core software for service providers. Its portfolio spanned a Virtualized Evolved Packet Core (vEPC), the UnityCloud 5G Core, Private Network Service, Network Slicing, and service-automation/analytics tooling, deployed by 100+ mobile operators including AT&T, Orange, Vodafone, and Telus. The company was acquired by Microsoft in March 2020 and folded into the Azure for Operators initiative; the affirmednetworks.com site now operates as a Microsoft company marketing presence with no independent public developer portal or API. Surfaced in the API Evangelist network as a portfolio company of Matrix Partners.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/affirmed.png
layout: provider
modified: '2026-07-17'
name: Affirmed Networks
nav: Providers
network: true
overview: 'Affirmed Networks is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Infrastructure, Telecommunications, 5G, and Mobile Core.


  Affirmed Networks'' developer surface includes engineering blog and 4 more developer resources.'
random_paper: 30
score:
  band: minimal
  composite: 6.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.68
      facet: regulatory
      mean: 20.4
      score: 9.2
      weight: 0.15
    base: 8.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.54
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 6.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 9.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/affirmed/affirmed-2026-07-25T181740.png
security:
- kind: domain-security
  name: Affirmed Networks Domain Security
  slug: affirmed-domain-security
  summary_line: TLSv1.3 · DMARC
slug: affirmed
tags:
- Company
- Infrastructure
- Telecommunications
- 5G
- Mobile Core
- Cloud-Native
- Network Functions Virtualization
- Acquired
website: https://www.affirmednetworks.com/
---
