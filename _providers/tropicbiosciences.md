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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/tropicbiosciences/hosts/tropicbiosciences-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/tropicbiosciences-hosts.yml
- group: other
  href: https://artifacts.apis.io/tropicbiosciences/vendors/tropicbiosciences-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/tropicbiosciences-vendors.yml
- group: auth
  href: https://artifacts.apis.io/tropicbiosciences/security/tropicbiosciences-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tropicbiosciences-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tropic.bio
- group: company
  title: ''
  type: Blog
  url: https://tropic.bio/news-articles/
- group: operate
  title: ''
  type: Support
  url: https://tropic.bio/contact/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tropic.bio/terms-and-privacy/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tropic.bio/terms-and-privacy/
coverage:
  checked: '2026-12-25'
  detail: Tropic Biosciences is an agricultural biotech R&D company (CRISPR gene editing for bananas and rice, based at Norwich Research Park); the corporate site has no developer or API section, api.tropic.bio does not resolve, and /api, /developer, /developers all 404.
  evidence:
  - status: 200
    url: https://tropic.bio
  - status: 404
    url: https://tropic.bio/api
  - status: 404
    url: https://tropic.bio/developers
  - status: 404
    url: https://tropic.bio/developer
  reason: not-a-software-company
  state: none
created: '2026-12-23'
description: Tropic Biosciences is a UK-based agricultural biotechnology company that applies CRISPR gene editing to tropical crops, including bananas and rice, to improve disease resistance, reduce pesticide reliance, and increase yields for growers. Its proprietary GEiGS platform combines the precision of gene editing with the versatility of gene silencing (RNAi) to develop traits such as the non-browning banana, with research headquartered at the Norwich Research Park in England.
image: https://tropic.bio/wp-content/uploads/2022/09/cropped-android-chrome-512x512-1.png
layout: provider
modified: '2026-12-25'
name: Tropic Biosciences
nav: Providers
network: true
overview: 'Tropic Biosciences is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Biotechnology, Agriculture, AgTech, Gene Editing, and CRISPR.


  Tropic Biosciences'' developer surface includes engineering blog, support, and 6 more developer resources.'
random_paper: 16
score:
  band: minimal
  composite: 8.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 9.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.63
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Tropic Biosciences Domain Security
  slug: tropicbiosciences-domain-security
  summary_line: TLSv1.3 · DMARC
slug: tropicbiosciences
tags:
- Biotechnology
- Agriculture
- AgTech
- Gene Editing
- CRISPR
- Plant Science
- Food Security
- Company
website: https://tropic.bio
---
