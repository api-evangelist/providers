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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 22.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API reference for SciTech Development's biotech platform, covering product information and clinical trial data as described on the Fenretinide page.
  name: SciTech Development API
  slug: scitech-development-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/scitech-development/llms/scitech-development-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/scitech-development-llms.txt
- group: agent
  href: https://artifacts.apis.io/scitech-development/well-known/scitech-development-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/scitech-development-well-known.yml
- group: other
  href: https://artifacts.apis.io/scitech-development/hosts/scitech-development-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/scitech-development-hosts.yml
- group: other
  href: https://artifacts.apis.io/scitech-development/vendors/scitech-development-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/scitech-development-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.scitechdevelopment.com/terms-and-conditions-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.scitechdevelopment.com/news
- group: other
  title: ''
  type: Leadership
  url: https://www.scitechdevelopment.com/team
- group: auth
  href: https://artifacts.apis.io/scitech-development/security/scitech-development-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/scitech-development-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.scitechdevelopment.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.scitechdevelopment.com/about
- group: docs
  title: ''
  type: Documentation
  url: https://www.scitechdevelopment.com/technology
- group: docs
  title: ''
  type: APIReference
  url: https://www.scitechdevelopment.com/fenretinide
coverage:
  checked: '2026-12-21'
  detail: Docs are served via a Wix site that renders content client‑side, preventing machine‑readable spec extraction.
  evidence:
  - status: 200
    url: https://www.scitechdevelopment.com/fenretinide
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-21'
description: SciTech Development is a biotechnology company focused on developing novel fenretinide formulations, including nano‑fenretinide, to address dermatological and oncological conditions. Based in Michigan, USA, the firm integrates advanced nanotechnology with pharmaceutical research to improve drug delivery and efficacy. Their platform combines proprietary lipid‑based carriers with rigorous clinical testing, aiming to bring safer, more effective treatments to market. The company maintains a public website that details its pipeline, scientific publications, and partnership opportunities, reflecting a commitment to transparency and innovation in the biotech sector.
image: https://static.wixstatic.com/media/0a9f6a_0cc4db97ab6448d289577e3f43ee9d9d~mv2.jpg/v1/fill/w_800,h_418,al_c/0a9f6a_0cc4db97ab6448d289577e3f43ee9d9d~mv2.jpg
layout: provider
modified: '2026-12-21'
name: SciTech Development
nav: Providers
network: true
overview: 'SciTech Development is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Biotechnology, Healthcare, Pharmaceuticals, Nanotechnology, and Michigan.


  SciTech Development''s developer surface includes documentation, API reference, and 10 more developer resources.'
random_paper: 11
score:
  band: emerging
  composite: 12.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 12.1
      score: 10.1
      weight: 0.15
    base: 12.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.52
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 78.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 10.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SciTech Development Domain Security
  slug: scitech-development-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: scitech-development
tags:
- Biotechnology
- Healthcare
- Pharmaceuticals
- Nanotechnology
- Michigan
- Company
website: https://www.scitechdevelopment.com/
---
