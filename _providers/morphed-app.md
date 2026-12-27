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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Morphed provides an AI image and video generation platform accessible via a web interface; no public machine‑readable API contract was found.
  name: Morphed API
  slug: morphed-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/morphed-app/plans/morphed-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/morphed-app-plans-pricing.yml
- group: auth
  title: ''
  type: Compliance
  url: https://morphed.app/security
- group: agent
  href: https://artifacts.apis.io/morphed-app/llms/morphed-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/morphed-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/morphed-app/well-known/morphed-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/morphed-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/morphed-app/hosts/morphed-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/morphed-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/morphed-app/vendors/morphed-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/morphed-app-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://morphed.app/tos
- group: operate
  title: ''
  type: Support
  url: https://morphed.app/support
- group: start
  title: ''
  type: SignUp
  url: https://morphed.app/register
- group: auth
  title: ''
  type: Security
  url: https://morphed.app/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://morphed.app/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://morphed.app/pricing
- group: company
  title: ''
  type: Blog
  url: https://morphed.app/blog
- group: auth
  href: https://artifacts.apis.io/morphed-app/security/morphed-app-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/morphed-app-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/morphed-app/security/morphed-app-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/morphed-app-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/morphed-app/security/morphed-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/morphed-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://morphed.app/
coverage:
  checked: '2026-11-19'
  detail: Morphed's website provides API reference pages but no public OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts.
  evidence:
  - status: 404
    url: https://api.morphed.app/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-19'
description: Morphed is an AI image and video generation platform offering a studio that combines over 100 models, including Veo, Kling, Seedance, Nano Banana, and Flux. Users can create images, videos, headshots, product shots, and more with a credit‑based pricing plan starting at $9/month. The service is built and operated by ZTabs, a software company based in Houston, Texas, and includes tools for video upscaling, UGC ads, and AI‑driven content creation.
image: https://morphed.app/og?t=Create+images+and+videos+with+AI&e=AI+image+%26+video+studio&s=Leading+image+and+video+models+in+one+studio.+Type+what+you+imagine.&p=%2F&i=%2Fhome2%2Fv2%2Fai-image-generation.webp&i=%2Fhome2%2Fv2%2Fproduct-studio.webp&i=%2Fhome2%2Fai-video-generation.webp&v=2
layout: provider
modified: '2026-11-19'
name: Morphed
nav: Providers
network: true
overview: 'Morphed is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Image Generation, Video Generation, Studio, and Platform.


  Morphed''s developer surface includes support, signup flow, pricing, engineering blog, and 13 more developer resources.'
plans:
- name: Morphed Plans Pricing
  plan_count: 5
  slug: morphed-app-plans-pricing
random_paper: 37
score:
  band: emerging
  composite: 24.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.86
      facet: regulatory
      mean: 17.9
      score: 23.6
      weight: 0.15
    base: 23.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.82
  coverage:
    artifact_dirs: 11
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 64.3
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 24.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 23.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Morphed Domain Security
  slug: morphed-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Morphed Vulnerability Disclosure
  slug: morphed-app-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Morphed Trust Center
  slug: morphed-app-trust-center
  summary_line: SOC 2, GDPR
slug: morphed-app
tags:
- Artificial Intelligence
- Image Generation
- Video Generation
- Studio
- Platform
website: https://morphed.app/
---
