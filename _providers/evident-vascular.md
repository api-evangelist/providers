---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - rate-limits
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/evident-vascular/security/evident-vascular-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/evident-vascular-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/evident-vascular/llms/evident-vascular-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/evident-vascular-llms.txt
- group: commercial
  href: https://artifacts.apis.io/evident-vascular/plans/evident-vascular-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/evident-vascular-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/evident-vascular/rate-limits/evident-vascular-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/evident-vascular-rate-limits.yml
- group: company
  title: ''
  type: Website
  url: https://evidentvascular.com/
- group: company
  title: ''
  type: Blog
  url: https://evidentvascular.com/newsroom/
- group: company
  title: ''
  type: BlogRSS
  url: https://evidentvascular.com/newsroom/feed/
- group: operate
  title: ''
  type: Support
  url: https://evidentvascular.com/contact/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://evidentvascular.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://evidentvascular.com/privacy-policy/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/evident-vascular/
- group: other
  href: https://artifacts.apis.io/evident-vascular/privacy/evident-vascular-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/evident-vascular-privacy-policy.yml
coverage:
  checked: '2026-08-12'
  detail: Evident Vascular is a pre-commercial medical device maker whose product is an IVUS catheter and console awaiting FDA 510(k) clearance, so its five-page WordPress marketing site has no developer section at all and every API host an integrator would try (api., developer., docs., app., portal.evidentvascular.com) is NXDOMAIN.
  evidence:
  - status: 404
    url: https://evidentvascular.com/developers
  - status: 404
    url: https://evidentvascular.com/openapi.json
  - status: 404
    url: https://evidentvascular.com/llms.txt
  - status: 404
    url: https://evidentvascular.com/.well-known/agent-card.json
  reason: not-a-software-company
  state: none
created: '2026-08-12'
description: Evident Vascular, Inc. is a San Jose, California medical device company developing the Evident Vascular Guidance System, an AI-powered intravascular ultrasound (IVUS) platform purpose-built for peripheral vascular image-guided therapy, with future capability intended for coronary procedures. The company came out of stealth in 2023 with a $35M Series A led by Vensana Capital and closed a Series B in March 2025 with Shangbay Capital and strategic investors, funding work toward FDA 510(k) clearance and a U.S. launch. The platform pairs an IVUS catheter and console with machine-learning image interpretation intended to improve vessel assessment and streamline the interventional workflow. Evident Vascular is pre-commercial and publishes no developer program, API, SDK, or machine-readable interface on its public web surface.
image: https://evidentvascular.com/wp-content/uploads/Evident_Vascular_Logo_White.png
layout: provider
modified: '2026-08-12'
name: Evident Vascular
nav: Providers
network: true
overview: 'Evident Vascular is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Medical Devices, Health, Imaging, and Artificial Intelligence.


  Evident Vascular''s developer surface includes engineering blog, support, and 10 more developer resources.'
plans:
- name: Evident Vascular Plans Pricing
  plan_count: 0
  slug: evident-vascular-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 0
  name: Evident Vascular Rate Limits
  slug: evident-vascular-rate-limits
score:
  band: minimal
  composite: 7.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.26
      facet: regulatory
      mean: 12.1
      score: 3.7
      weight: 0.15
    base: 8.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.52
  coverage:
    artifact_dirs: 11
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
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 7.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 3.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/evident-vascular/evident-vascular-2026-09-02T145435.png
security:
- kind: domain-security
  name: Evident Vascular Domain Security
  slug: evident-vascular-domain-security
  summary_line: TLSv1.3 · DMARC
slug: evident-vascular
tags:
- Company
- Medical Devices
- Health
- Imaging
- Artificial Intelligence
- Cardiovascular
- Ultrasound
- Medical Imaging
website: https://evidentvascular.com/
---
