---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - '{''url'': ''https://gobonfire.com'', ''status'': 301, ''note'': ''declared website redirects to https://eunasolutions.com/solutions/procurement/?utm_source=redirect&utm_medium=referral&utm_content=bonfire — a different registrable domain (gobonfire.com -> eunasolutions.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/bonfire-interactive/security/bonfire-interactive-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bonfire-interactive-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/bonfire-interactive/security/bonfire-interactive-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/bonfire-interactive-vulnerability-disclosure.yml
- group: company
  title: ''
  type: Website
  url: https://gobonfire.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://eunasolutions.com/solutions/procurement/
- group: operate
  title: ''
  type: Support
  url: https://help.eunasolutions.com/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://eunasolutions.com/resources/type/blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://eunasolutions.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://eunasolutions.com/privacy-policy/
- group: auth
  title: ''
  type: Security
  url: https://eunasolutions.com/security-euna-solutions/
- group: start
  title: ''
  type: Login
  url: https://eunasolutions.com/login/
created: '2026-07-17'
description: Bonfire Interactive is a strategic sourcing and procurement software company serving the public sector, based in the Kitchener-Waterloo region of Ontario, Canada. Its GoBonfire platform digitizes RFP/RFQ sourcing, bid evaluation and scoring, supplier management, and contract workflows for government agencies, education, healthcare, utilities, and nonprofit organizations. Bonfire was acquired by GTY Technology Holdings in 2019, and has since been consolidated — alongside IonWave, EqualLevel, and DemandStar — into Euna Solutions as Euna Procurement, a full-cycle public-sector procurement suite spanning sourcing, contracting, marketplace purchasing, invoicing, and supplier management. The gobonfire.com domain now redirects to eunasolutions.com. Bonfire does not publish a public developer API program or OpenAPI definition; this profile is maintained for API Evangelist network completeness and demand tracking.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bonfire-interactive.png
layout: provider
modified: '2026-07-18'
name: Bonfire Interactive
nav: Providers
network: true
overview: 'Bonfire Interactive is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Procurement, Strategic Sourcing, Public Sector, and GovTech.


  Bonfire Interactive''s developer surface includes support, engineering blog, and 8 more developer resources.'
random_paper: 8
score:
  band: emerging
  composite: 16.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.11
      facet: regulatory
      mean: 13.3
      score: 20.7
      weight: 0.15
    base: 14.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.97
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 48.2
    operational_transparency: 9.5
  previous_composite: 16.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 20.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bonfire-interactive/bonfire-interactive-2026-07-25T203551.png
security:
- kind: domain-security
  name: Bonfire Interactive Domain Security
  slug: bonfire-interactive-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Bonfire Interactive Vulnerability Disclosure
  slug: bonfire-interactive-vulnerability-disclosure
  summary_line: Hackerone
slug: bonfire-interactive
tags:
- Company
- Procurement
- Strategic Sourcing
- Public Sector
- GovTech
- Government
- Contract Management
- Supplier Management
- RFP
- Software-as-a-Service
website: https://gobonfire.com
---
