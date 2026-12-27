---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/filmai-ai/plans/filmai-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/filmai-ai-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/filmai-ai/llms/filmai-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/filmai-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/filmai-ai/well-known/filmai-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/filmai-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/filmai-ai/hosts/filmai-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/filmai-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/filmai-ai/vendors/filmai-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/filmai-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/filmai-ai/security/filmai-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/filmai-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://filmai.ai/
- group: commercial
  title: ''
  type: Pricing
  url: https://filmai.ai/en/pricing
- group: start
  title: ''
  type: SignUp
  url: https://filmai.ai/sign-up
- group: start
  title: ''
  type: Login
  url: https://filmai.ai/en/sign-in
- group: operate
  title: ''
  type: Support
  url: https://filmai.ai/en/help
- group: operate
  title: ''
  type: HelpCenter
  url: https://filmai.ai/en/help
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://filmai.ai/en/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://filmai.ai/en/terms
coverage:
  checked: '2026-11-07'
  detail: Cinema Master Pro is a consumer-facing AI film studio; filmai.ai publishes a marketing site, pricing, and a help center but no developer documentation, no API reference, and no api subdomain (api.filmai.ai does not resolve in DNS).
  evidence:
  - status: 0
    url: https://api.filmai.ai/
  - status: 404
    url: https://filmai.ai/en/developers
  - status: 307
    url: https://filmai.ai/docs
  - status: 307
    url: https://filmai.ai/api
  reason: no-developer-program
  state: none
created: '2026-11-07'
description: Cinema Master Pro (filmai.ai) is an AI film studio from NEXTFRAME AI STUDIO, a Taiwan-based company led by Baidao that turns a single sentence or a script into a finished short film, short drama, music video or ad. The product walks a creator through four stops — Script, Storyboard, Art and Shoot — generating a storyboard, cast and sets, then shooting each segment on Seedance 2.5 with locked characters and sets, kept takes, and automatic credit refunds for failed generations.
image: https://filmai.ai/opengraph-image
layout: provider
modified: '2026-11-07'
name: Cinema Master Pro
nav: Providers
network: true
overview: 'Cinema Master Pro is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Video, Film, Generative AI, and Video Generation.


  Cinema Master Pro''s developer surface includes pricing, signup flow, support, and 11 more developer resources.'
plans:
- name: Cinema Master Pro Plans Pricing
  plan_count: 2
  slug: filmai-ai-plans-pricing
random_paper: 33
score:
  band: emerging
  composite: 14.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 17.9
      score: 15.2
      weight: 0.15
    base: 15.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.6
  coverage:
    artifact_dirs: 8
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - taiwan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 14.6
  provenance: null
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Cinema Master Pro Domain Security
  slug: filmai-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: filmai-ai
tags:
- Artificial Intelligence
- Video
- Film
- Generative AI
- Video Generation
- Storyboard
- Short Drama
- Taiwan
- Creative Tools
- Media Production
website: https://filmai.ai/
---
