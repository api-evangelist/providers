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
  href: https://artifacts.apis.io/getcraft/security/getcraft-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getcraft-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getcraft.com
- group: company
  title: ''
  type: Blog
  url: https://marketingcraft.getcraft.com
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.getcraft.com/en/knowledge
- group: commercial
  title: ''
  type: TermsOfService
  url: https://getcraft.com/terms-and-condition
- group: start
  title: ''
  type: SignUp
  url: https://getcraft.com/sign-up-home
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/GetCraft
- group: auth
  href: https://artifacts.apis.io/getcraft/security/getcraft-security-policy.yml
  title: ''
  type: SecurityPolicy
  url: security/getcraft-security-policy.yml
- group: agent
  href: https://artifacts.apis.io/getcraft/llms/getcraft-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/getcraft-llms.txt
coverage:
  checked: '2026-08-12'
  detail: Every GetCraft host is dark — getcraft.com and api.getcraft.com sit behind a Google Cloud load balancer that answers HTTP 502 on every path including / and /.well-known/*, help.getcraft.com (HubSpot) and marketingcraft.getcraft.com (Webflow) both fail the TLS handshake with deprovisioned certificates, and the getcraft.com registration expires 2026-08-27 with no renewal since 2025-08-12; the only GetCraft surface still serving is its 2020-vintage security-policy GitBook.
  evidence:
  - status: 502
    url: https://getcraft.com/
  - status: 502
    url: https://api.getcraft.com/openapi.json
  - status: 502
    url: https://getcraft.com/.well-known/agent-card.json
  - status: 200
    url: https://getcraft.gitbook.io/security-policy
  reason: defunct
  state: none
created: '2026-07-17'
description: GetCraft is a Southeast Asian creative and content-marketing marketplace, headquartered in Indonesia and backed by 500 Global, that brands itself as "The Creative Industry's Premium Directory." It connects brands and agencies with a vetted network of freelance creators and production partners ("Crafters") for content, video, design, advertising, and marketing work, spanning a talent Directory, a Jobs board, Managed project services, and a Community. Its companion publication, MarketingCraft, is a bilingual (English/Indonesian) content hub of articles, events, tutorials, jobs, and research for marketers and creators. GetCraft exposes no public developer or API surface; this record is an identity/enrichment profile.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/getcraft.png
layout: provider
modified: '2026-08-12'
name: GetCraft
nav: Providers
network: true
overview: 'GetCraft is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Content Marketing, Creative Marketplace, Freelance Talent, and Advertising.


  GetCraft''s developer surface includes engineering blog, signup flow, and 7 more developer resources.'
random_paper: 8
score:
  band: minimal
  composite: 9.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 10.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.03
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 9.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 3.5
    discoverability: 55.4
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - indonesia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  previous_composite: 9.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/getcraft/getcraft-2026-10-11T185344.png
security:
- kind: domain-security
  name: GetCraft Domain Security
  slug: getcraft-domain-security
  summary_line: TLSv1.3
slug: getcraft
tags:
- Company
- Content Marketing
- Creative Marketplace
- Freelance Talent
- Advertising
- Marketing
- Indonesia
- Southeast Asia
website: https://getcraft.com
---
