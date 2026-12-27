---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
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
artifact_total: 5
common:
- group: other
  title: Sherwin-Williams
  type: ParentCompany
  url: https://apis.io/providers/sherwin-williams/
- group: auth
  href: https://artifacts.apis.io/valspar/security/valspar-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/valspar-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/valspar
- group: company
  title: Website
  type: Website
  url: https://www.valspar.com
- group: other
  title: Color Tools
  type: Product
  url: https://www.valspar.com/en/colors/color-tools
- group: other
  title: Color Visualizer
  type: Product
  url: https://www.valspar.com/en/colors/color-tools
- group: company
  title: Sherwin-Williams Parent Company
  type: Website
  url: https://www.sherwin-williams.com
- group: docs
  title: Sherwin-Williams Design Tool Integrations
  type: Documentation
  url: https://www.sherwin-williams.com/architects-specifiers-designers/inspiration/styles-and-techniques/SW-ART-STIR-DESIGN-TOOL
- group: build
  title: BIMsmith Integration
  type: Integrations
  url: https://www.bimsmith.com
- group: other
  title: ColorSnap Professional Tools
  type: Product
  url: https://www.swcolorsnap.com
- group: docs
  title: Sherwin-Williams Color PDF
  type: Schema
  url: https://images.sherwin-williams.com/content_images/sw-pdf-sherwin-williams-colorc.pdf
- group: docs
  title: Wikipedia
  type: Documentation
  url: https://en.wikipedia.org/wiki/Valspar
- group: company
  title: ''
  type: Blog
  url: https://www.valspar.com/en/about-valspar/newsroom
created: '2026-05-03'
description: The Valspar Corporation was a global manufacturer of paints and coatings founded in 1806 before being acquired by Sherwin-Williams in 2017 for approximately $11.3 billion. Valspar continues to operate as a brand within Sherwin-Williams, offering consumer paints, industrial coatings, and protective coatings. Digital tools include color visualizers, virtual painters, and color consultation services. No public developer API is available; color and product integrations are available through Sherwin-Williams' partner programs including BIMsmith and Autodesk Revit.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/valspar.png
json_schemas:
- name: Valspar Paint Color
  property_count: 8
  slug: valspar-color
json_structures:
- name: Valspar Color Structure
  property_count: 0
  slug: valspar-color-structure
jsonld:
- class_count: 6
  name: Valspar Context
  property_count: 14
  slug: valspar-context
layout: provider
modified: '2026-05-03'
name: Valspar
nav: Providers
network: true
overview: 'Valspar is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Paint, Coatings, Manufacturing, Consumer Goods, and Fortune 1000.


  The Valspar catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Valspar''s developer surface includes documentation, engineering blog, and 11 more developer resources.'
press:
- date: ''
  title: PGA Tour in significant Valspar, Dream Finders Homes ...
  url: https://www.sportcal.com/sponsorship/pga-tour-in-significant-valspar-dream-finders-homes-renewals/
- date: ''
  title: Press Releases
  url: https://www.ftc.gov/news-events/news/press-releases?utm_adgroup=Bills_HARP_Dupe_Mobile&utm_term=tbillqtrssm.jpg_1be794_Bills_HARP_Dupe_Mobile_date&vt_session_id=BE3450E055D711E9B2D9BC764E10CDDC&page=441
- date: ''
  title: Sherwin-Williams Completes Acquisition Of Valspar ...
  url: https://www.prnewswire.com/news-releases/sherwin-williams-completes-acquisition-of-valspar-creates-the-global-leader-in-paint-and-coatings-300467108.html
- date: ''
  title: Valspar® Announces "Warm Eucalyptus" as 2026 Color of ...
  url: https://www.prnewswire.com/news-releases/valspar-announces-warm-eucalyptus-as-2026-color-of-the-year-302522300.html
- date: ''
  title: Sherwin-Williams paint company to buy Valspar for $9.3 ...
  url: https://www.reuters.com/article/business/sherwin-williams-paint-company-to-buy-valspar-for-93-billion-idUSKCN0WM0W1/
random_paper: 1
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Valspar — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: valspar-jsonschema-spectral-rules
score:
  band: emerging
  composite: 11.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.9
      facet: regulatory
      mean: 15.1
      score: 9.1
      weight: 0.15
    base: 12.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.79
  coverage:
    artifact_dirs: 11
    catalog_earned: 41.3
    catalog_earned_first_party: 0.0
    catalog_gap: 73.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 9.8
    contract_quality: 17.5
    developer_ergonomics: 11.6
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 11.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/valspar/valspar-2026-06-20T200759.png
security:
- kind: domain-security
  name: Valspar Domain Security
  slug: valspar-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: valspar
tags:
- Paint
- Coatings
- Manufacturing
- Consumer Goods
- Fortune 1000
website: https://www.valspar.com
---
