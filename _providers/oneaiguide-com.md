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
    well_known_catalog: true
  schema_version: '0.2'
  score: 2.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Public API & status information referenced on the website, but no machine‑readable specification was found.
  name: One AI Guide API
  slug: one-ai-guide-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/oneaiguide-com/security/oneaiguide-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/oneaiguide-com-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/oneaiguide-com/llms/oneaiguide-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/oneaiguide-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/oneaiguide-com/well-known/oneaiguide-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/oneaiguide-com-security.txt
- group: agent
  href: https://artifacts.apis.io/oneaiguide-com/well-known/oneaiguide-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/oneaiguide-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/oneaiguide-com/hosts/oneaiguide-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/oneaiguide-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://oneaiguide.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://oneaiguide.com/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://oneaiguide.com/news
- group: start
  title: ''
  type: GettingStarted
  url: https://oneaiguide.com/guides/make-a-user-onboarding-video
- group: docs
  title: ''
  type: APIReference
  url: https://oneaiguide.com/guides
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/OneAiGuide
- group: auth
  href: https://artifacts.apis.io/oneaiguide-com/security/oneaiguide-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/oneaiguide-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/oneaiguide-com/security/oneaiguide-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/oneaiguide-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://oneaiguide.com/
coverage:
  checked: '2026-11-19'
  detail: The website mentions a Public API but no OpenAPI/Swagger/GraphQL spec is publicly accessible.
  evidence:
  - status: 404
    url: https://oneaiguide.com/openapi.json
  - status: 404
    url: https://oneaiguide.com/openapi.yaml
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-19'
description: One AI Guide is an independent directory that discovers, compares, and reviews AI software tools. It offers free browsing of tool comparisons, public guides, prompts, and AI stacks, while providing paid accounts for deeper features like saved favorites, handbooks, and academy courses. The platform is operated by LUMIVEX, a sole proprietorship based in the Netherlands, and emphasizes transparent privacy policies and data handling.
image: https://oneaiguide.com/og/home-v2.jpg
layout: provider
modified: '2026-11-19'
name: One AI Guide
nav: Providers
network: true
overview: 'One AI Guide is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Directory, Tools, Comparison, and Netherlands.


  One AI Guide''s developer surface includes getting-started guide, API reference, and 12 more developer resources.'
random_paper: 14
score:
  band: emerging
  composite: 17.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 16.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.36
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 76.8
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - netherlands
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - benelux
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.4
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: One AI Guide Domain Security
  slug: oneaiguide-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: One AI Guide Vulnerability Disclosure
  slug: oneaiguide-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: oneaiguide-com
tags:
- Artificial Intelligence
- Directory
- Tools
- Comparison
- Netherlands
website: https://oneaiguide.com/
---
