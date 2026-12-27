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
artifact_total: 10
common:
- group: auth
  href: https://artifacts.apis.io/bain-and-company/security/bain-and-company-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bain-and-company-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Bain
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/bain-and-company
- group: company
  title: ''
  type: Website
  url: https://www.bain.com/
- group: other
  title: ''
  type: Insights
  url: https://www.bain.com/insights/
- group: other
  title: ''
  type: NPSPrism
  url: https://www.npsprism.com/
- group: company
  title: ''
  type: Careers
  url: https://www.bain.com/careers/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bain.com/about/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.bain.com/about/terms-of-use/
- group: operate
  title: ''
  type: Contact
  url: https://www.bain.com/contact-us/
- group: auth
  title: ''
  type: Compliance
  url: ''
created: '2026-05-05'
description: Bain & Company is a global management consulting firm and one of the prestigious Big Three strategy consultancies. Bain does not publish a commercial public developer portal; technology integration is delivered through client-specific advisory engagements, Bain proprietary tools (NPS Prism, Helix, Vector), and a Bain-published Insights / research surface that is consumed via the bain.com website and feeds rather than developer APIs.
features:
- description: Bain publishes industry reports, the Global Private Equity Report, the Technology Report, and other research available via bain.com.
  name: Bain Insights and Research
- description: NPS Prism is a Bain-built customer experience benchmarking product delivered as a SaaS service to subscribers.
  name: NPS Prism Benchmarking
- description: Helix is Bain's organizational and operating-model diagnostic, delivered through consulting engagements.
  name: Helix Operating Model
- description: Vector is Bain's digital transformation accelerator, combining proprietary methodologies with partner technology.
  name: Vector Digital Platform
- description: Active engagements use Bain-managed secure data rooms and analytic environments rather than public APIs.
  name: Client Engagement Workspaces
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bain-and-company.png
layout: provider
modified: '2026-05-16'
name: Bain & Company
nav: Providers
network: true
overview: Bain & Company is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Consulting, Strategy, and Professional Services.
random_paper: 6
score:
  band: minimal
  composite: 7.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.68
      facet: regulatory
      mean: 15.1
      score: 10.6
      weight: 0.15
    base: 8.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.57
  coverage:
    artifact_dirs: 3
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 46.4
    operational_transparency: 4.8
  previous_composite: 7.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Bain & Company Domain Security
  slug: bain-and-company-domain-security
  summary_line: TLSv1.3 · DMARC
slug: bain-and-company
tags:
- Consulting
- Strategy
- Professional Services
use_cases:
- description: C-suite advisory on corporate, growth, M&A, customer, and digital strategy.
  name: Strategy Advisory
- description: Companies benchmark customer experience and NPS performance across competitors via NPS Prism.
  name: Customer Experience Benchmarking
- description: Commercial due diligence, value creation planning, and exit advisory for PE sponsors and corporate buyers.
  name: Private Equity Diligence
- description: Operating-model redesign and AI deployment delivered jointly with Bain partners and proprietary accelerators.
  name: Digital and AI Transformation
website: https://www.bain.com/
---
