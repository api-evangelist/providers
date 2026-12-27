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
- group: auth
  href: https://artifacts.apis.io/sourceful/security/sourceful-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/sourceful-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/sourceful/security/sourceful-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sourceful-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.sourceful.com
- group: commercial
  title: ''
  type: Pricing
  url: https://www.sourceful.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.sourceful.com/blog
- group: other
  title: ''
  type: CaseStudies
  url: https://www.sourceful.com/case-studies
- group: operate
  title: ''
  type: Contact
  url: https://www.sourceful.com/contact
- group: other
  title: ''
  type: Riverflow
  url: https://www.sourceful.com/riverflow
- group: other
  title: ''
  type: PackagingDesign
  url: https://www.sourceful.com/packaging-design
- group: other
  title: ''
  type: LogoDesign
  url: https://www.sourceful.com/logo-design
- group: other
  title: ''
  type: AIPhotoshoot
  url: https://www.sourceful.com/ai-photoshoot
- group: other
  title: ''
  type: EditImage
  url: https://www.sourceful.com/edit-image
- group: auth
  title: ''
  type: Trustpilot
  url: https://www.trustpilot.com/review/sourceful.com
- group: company
  title: ''
  type: LinkedIn
  url: https://uk.linkedin.com/company/sourceful-com
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/sourceful_com
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/sourceful.com
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/sourceful
- group: company
  title: ''
  type: Crunchbase
  url: https://www.crunchbase.com/organization/sourceful
- group: other
  title: ''
  type: PitchBook
  url: https://pitchbook.com/profiles/company/458715-25
created: '2026-05-24'
description: Sourceful is a Manchester, United Kingdom packaging technology company that began as a sustainable packaging marketplace connecting brands with vetted manufacturers and offering data-driven carbon footprint, life-cycle, and recyclability metrics for every packaging design. Founded in 2020 by Wing Chan and Charlie Bradshaw, the company raised roughly $32M from investors including Index Ventures, Coatue, and Eka Ventures, and grew to over 100 employees serving climate-conscious consumer brands. Since 2024–2025 Sourceful has pivoted toward AI-powered visual design for packaging, releasing Sourceful 3.0 and Riverflow 1, a proprietary image-editing foundation model marketed as state-of-the-art for design-grade, print-ready packaging artwork. The current product line covers AI logo design, packaging design, AI product photography, image editing, packaging ranges, flavor/variant ranges, brand moodboards, and (announced) product mockups and social ads. Sourceful is ISO 42001 certified
  for AI management. As of this profile the company does not publish a public developer API, SDK, OpenAPI specification, or open-source GitHub organization for the packaging/design platform, and the original sustainable-packaging marketplace surface and supplier-facing carbon footprint API have been superseded by the AI design product; there is no Sourceful developer portal at this time. The unrelated github.com/sourceful organization belongs to Pony Foo, not this company, and sourceful.energy is a separate distributed-energy-resource platform unrelated to Sourceful Ltd.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sourceful.png
layout: provider
modified: '2026-05-24'
name: Sourceful
nav: Providers
network: true
overview: 'Sourceful is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Packaging, Sustainable Packaging, Packaging Design, Visual AI, and Generative AI.


  Sourceful''s developer surface includes pricing, engineering blog, and 17 more developer resources.'
random_paper: 24
score:
  band: minimal
  composite: 6.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.57
      facet: regulatory
      mean: 17.9
      score: 7.4
      weight: 0.15
    base: 8.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.69
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 6.7
  provenance: null
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 7.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sourceful/sourceful-2026-06-20T194223.png
security:
- kind: domain-security
  name: Sourceful Domain Security
  slug: sourceful-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Sourceful Trust Center
  slug: sourceful-trust-center
  summary_line: SOC 2, ISO 27001
slug: sourceful
tags:
- Packaging
- Sustainable Packaging
- Packaging Design
- Visual AI
- Generative AI
- Image Editing
- Brand Design
- Logo Design
- Product Photography
- Carbon Footprint
- Life Cycle Assessment
- Sustainability
- Manufacturing
- Marketplace
- Consumer Brand
- ISO 42001
- Riverflow
- Manchester
- United Kingdom
website: https://www.sourceful.com
---
