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
- group: company
  title: ''
  type: BlogRSS
  url: https://www.omnicare.com/feed/
- group: auth
  href: https://artifacts.apis.io/omnicare/security/omnicare-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/omnicare-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/omnicare
- group: company
  title: ''
  type: Website
  url: https://www.omnicare.com
- group: company
  title: ''
  type: About
  url: https://www.omnicare.com/about-omnicare
- group: start
  title: ''
  type: Customer Portal
  url: https://www.omniview.com
- group: start
  title: ''
  type: Customer Portal
  url: https://www.myomniview.com
- group: company
  title: ''
  type: Careers
  url: https://www.omnicare.com/careers
- group: operate
  title: ''
  type: Contact
  url: https://www.omnicare.com/contact-us
created: '2026-03-21'
description: Omnicare is a long-term care pharmacy services company providing pharmacy services to long-term care facilities, senior living communities, and other healthcare providers. Customer-facing portals (Omniview, MyOmniview) exist for clients but no public developer APIs have been documented at this time.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/omnicare.png
layout: provider
modified: '2026-10-06'
name: Omnicare
nav: Providers
network: true
overview: Omnicare is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Healthcare, Long-Term Care, Pharmacy, and Senior Living.
press:
- date: ''
  title: Omnicare Initiates Voluntary Chapter 11 Process
  url: https://www.prnewswire.com/news-releases/omnicare-initiates-voluntary-chapter-11-process-302563245.html
- date: ''
  title: CVS Health Subsidiary Omnicare Files for Bankruptcy After ...
  url: https://www.pymnts.com/healthcare/2025/cvs-health-subsidiary-omnicare-files-for-bankruptcy-after-civil-lawsuit-judgment/
- date: ''
  title: Omnicare - ServiceNow – Customer Story
  url: https://www.servicenow.com/customers/omnicare.html
- date: ''
  title: Omnicare Advances Court-Supervised Process While ...
  url: https://www.prnewswire.com/news-releases/omnicare-advances-court-supervised-process-while-continuing-to-deliver-enhanced-value-to-customers-302731896.html
- date: ''
  title: Federal Court Imposes Nearly $1 Billion in FCA Damages ...
  url: https://www.afslaw.com/perspectives/investigations-blog/federal-court-imposes-nearly-1-billion-fca-damages-and-penalties
random_paper: 6
score:
  band: minimal
  composite: 3.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 12.1
      score: 2.7
      weight: 0.15
    base: 4.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.23
  coverage:
    artifact_dirs: 7
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 46.4
    operational_transparency: 0.0
  previous_composite: 3.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 2.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/omnicare/omnicare-2026-06-20T190705.png
security:
- kind: domain-security
  name: Omnicare Domain Security
  slug: omnicare-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: omnicare
tags:
- Healthcare
- Long-Term Care
- Pharmacy
- Senior Living
website: https://www.omnicare.com
---
