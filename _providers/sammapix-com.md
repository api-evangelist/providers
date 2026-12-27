---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    error_semantics: derived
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://www.sammapix.com
  baseurl_source: declared
  description: The Health API from SammaPix — 1 operation(s) for health.
  name: SammaPix Health API
  slug: sammapix-com-health-api
- baseURL: https://www.sammapix.com
  baseurl_source: declared
  description: The Pipeline API from SammaPix — 1 operation(s) for pipeline.
  name: SammaPix Pipeline API
  slug: sammapix-com-pipeline-api
- baseURL: https://www.sammapix.com
  baseurl_source: declared
  description: The SammaPix API — Image & PDF Processing For AI Agents API from SammaPix — 1 operation(s) for sammapix api — image & pdf processing for ai agents.
  name: SammaPix SammaPix API — Image & PDF Processing For AI Agents API
  slug: sammapix-com-sammapix-api-image-pdf-processing-for-ai-agents-api
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/sammapix-com/plans/sammapix-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sammapix-com-plans-pricing.yml
- group: auth
  title: ''
  type: Security
  url: https://www.sammapix.com/privacy
- group: design
  href: https://artifacts.apis.io/sammapix-com/errors/sammapix-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sammapix-com-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/sammapix-com/llms/sammapix-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sammapix-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/sammapix-com/well-known/sammapix-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sammapix-com-security.txt
- group: auth
  href: https://artifacts.apis.io/sammapix-com/well-known/sammapix-com-sammapix-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sammapix-com-sammapix-security.txt
- group: agent
  href: https://artifacts.apis.io/sammapix-com/well-known/sammapix-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sammapix-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/sammapix-com/hosts/sammapix-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sammapix-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/sammapix-com/vendors/sammapix-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sammapix-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://www.sammapix.com/auth/signin
- group: auth
  href: https://artifacts.apis.io/sammapix-com/security/sammapix-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/sammapix-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/sammapix-com/security/sammapix-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sammapix-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sammapix.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.sammapix.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.sammapix.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.sammapix.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.sammapix.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sammapix.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sammapix.com/privacy
created: '2026-11-23'
description: SammaPix provides free AI-powered photo tools, image compression, conversion, and optimization services. The platform offers a suite of utilities such as WebP compression, HEIC conversion, AI-based renaming, EXIF removal, film filters, watermarking, cropping, duplicate detection, and batch resizing. It targets both casual users and AI agents, emphasizing no sign‑up, no watermarks, and a user‑friendly web interface. Founded by photographer Luca Sammarco, SammaPix aims to simplify photo handling for individuals and developers alike, with an open API for integration.
image: https://www.sammapix.com/og-image.png
layout: provider
modified: '2026-11-23'
name: SammaPix
nav: Providers
network: true
overview: 'SammaPix publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Health API, Pipeline API, and SammaPix API — Image & PDF Processing For AI Agents API. Tagged areas include Photos, Artificial Intelligence, Image Processing, and OpenAPI.


  SammaPix''s developer surface includes documentation, pricing, engineering blog, and 16 more developer resources.'
plans:
- name: SammaPix Plans Pricing
  plan_count: 3
  slug: sammapix-com-plans-pricing
random_paper: 28
score:
  band: developing
  composite: 40.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.56
      facet: regulatory
      mean: 15.1
      score: 25.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 39.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.06
  coverage:
    artifact_dirs: 13
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 55.8
    developer_ergonomics: 20.9
    discoverability: 75.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 40.1
  provenance:
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: SammaPix Domain Security
  slug: sammapix-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: SammaPix Vulnerability Disclosure
  slug: sammapix-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: sammapix-com
tags:
- Photos
- Artificial Intelligence
- Image Processing
- OpenAPI
website: https://sammapix.com/
---
