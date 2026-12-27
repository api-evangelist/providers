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
api_count: 1
apis:
- description: Developer resources for Deckers Outdoor APIs (none publicly documented).
  name: Deckers Outdoor API
  slug: deckers-outdoor-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/deckers-outdoor/security/deckers-outdoor-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/deckers-outdoor-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/deckers-outdoor/well-known/deckers-outdoor-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/deckers-outdoor-security.txt
- group: auth
  href: https://artifacts.apis.io/deckers-outdoor/well-known/deckers-outdoor-deckers-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/deckers-outdoor-deckers-security.txt
- group: agent
  href: https://artifacts.apis.io/deckers-outdoor/well-known/deckers-outdoor-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/deckers-outdoor-well-known.yml
- group: other
  href: https://artifacts.apis.io/deckers-outdoor/hosts/deckers-outdoor-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/deckers-outdoor-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.deckers.com/index.php/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.deckers.com/index.php/privacy-policy
- group: docs
  title: ''
  type: Documentation
  url: https://dev.deckers.com/
- group: auth
  href: https://artifacts.apis.io/deckers-outdoor/security/deckers-outdoor-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/deckers-outdoor-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/deckers-outdoor/security/deckers-outdoor-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/deckers-outdoor-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.deckers.com
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/deckers-brands
coverage:
  checked: '2026-12-20'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found despite a developer portal at dev.deckers.com.
  evidence:
  - status: 200
    url: https://dev.deckers.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-05-05'
description: Deckers Outdoor, part of Deckers Brands, designs, markets and distributes a portfolio of lifestyle footwear, apparel and accessories. The company operates iconic brands such as UGG, HOKA ONE ONE, Teva, and Sanuk, focusing on innovative designs and sustainable practices. Its corporate site provides information on brand stories, corporate responsibility, investor relations, career opportunities, and privacy policies, reflecting its commitment to the human spirit and community engagement.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/deckers-outdoor.png
layout: provider
modified: '2026-05-05'
name: Deckers Outdoor
nav: Providers
network: true
overview: 'Deckers Outdoor is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Brands, Culture, Careers, Investor, and Responsibility.


  Deckers Outdoor''s developer surface includes documentation and 11 more developer resources.'
random_paper: 2
score:
  band: emerging
  composite: 13.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.19
      facet: regulatory
      mean: 15.1
      score: 23.0
      weight: 0.15
    base: 12.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.93
  coverage:
    artifact_dirs: 10
    catalog_earned: 29.0
    catalog_earned_first_party: 0.0
    catalog_gap: 86.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 13.7
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 62.5
    operational_transparency: 9.5
  previous_composite: 0.2
  provenance:
    conformance: unknown
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/deckers-outdoor/deckers-outdoor-2026-06-20T175753.png
security:
- kind: domain-security
  name: Deckers Outdoor Domain Security
  slug: deckers-outdoor-domain-security
  summary_line: TLSv1.2 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Deckers Outdoor Vulnerability Disclosure
  slug: deckers-outdoor-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: deckers-outdoor
tags:
- Brands
- Culture
- Careers
- Investor
- Responsibility
- Press Releases
website: https://www.deckers.com
---
