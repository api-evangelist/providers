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
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://avantarte.com/
- group: operate
  title: ''
  type: Support
  url: https://avantarte.com/support
- group: start
  title: ''
  type: SignUp
  url: https://avantarte.com/sign-up
- group: commercial
  title: ''
  type: TermsOfService
  url: https://avantarte.com/support/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://avantarte.com/support/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/avantarte
- group: auth
  href: https://artifacts.apis.io/avant-arte/security/avant-arte-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/avant-arte-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://github.com/avantarte/Vulnerability-Disclosure
- group: auth
  href: https://artifacts.apis.io/avant-arte/security/avant-arte-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/avant-arte-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/avant-arte/llms/avant-arte-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/avant-arte-llms.txt
- group: commercial
  href: https://artifacts.apis.io/avant-arte/terms/avant-arte-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/avant-arte-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/avant-arte/privacy/avant-arte-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/avant-arte-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/avant-arte/eligibility/avant-arte-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/avant-arte-eligibility.yml
created: '2026-07-17'
description: Avant Arte is a global online art marketplace for discovering and collecting limited edition prints, sculptures and digital works produced in close collaboration with leading contemporary artists. Founded in the Netherlands, the platform works directly with 250+ artists on exclusive editions and release "draws", offering authentication, custom framing, gift cards, and expert collector support. It surfaced in the API Evangelist network as a portfolio company of Bessemer Venture Partners and Prosus Ventures in the marketplaces sector. Avant Arte does not publish a public developer API; this profile has been enriched from its public web, security, and organizational surfaces.
image: https://avantarte.com/api/og?overline=Avant%20Arte&title=Discover%20and%20buy%20works%20from%20the%20world%27s%20most%20exciting%20artists
layout: provider
modified: '2026-07-18'
name: Avant Arte
nav: Providers
network: true
overview: 'Avant Arte is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Marketplace, Art, E-Commerce, and Collectibles.


  Avant Arte''s developer surface includes support, signup flow, and 11 more developer resources.'
random_paper: 11
score:
  band: emerging
  composite: 17.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.02
      facet: regulatory
      mean: 15.1
      score: 21.9
      weight: 0.15
    base: 16.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.02
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 14.3
  previous_composite: 17.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/avant-arte/avant-arte-2026-07-25T201906.png
security:
- kind: domain-security
  name: Avant Arte Domain Security
  slug: avant-arte-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Avant Arte Vulnerability Disclosure
  slug: avant-arte-vulnerability-disclosure
  summary_line: contact published
slug: avant-arte
tags:
- Company
- Marketplace
- Art
- E-Commerce
- Collectibles
- Contemporary Art
- Print
website: https://avantarte.com/
---
