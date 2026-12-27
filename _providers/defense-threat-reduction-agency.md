---
access_model:
  confidence: low
  gated_conflict: 'x-api-posture: private but 4 published API entries'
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-26'
api_count: 4
apis:
- description: Public-facing website of the Defense Threat Reduction Agency providing organizational information, leadership, news, and links to mission-area programs. The site does not expose a developer API.
  name: DTRA Website
  slug: defense-threat-reduction-agency-website
- description: The DTRA Information Analysis Center provides scientific and technical information services to the Counter-WMD community, including a managed library of technical reports and analysis products. Public
  name: DTRA Information Analysis Center (DTRIAC)
  slug: defense-threat-reduction-agency-dtriac
- description: Procurement and partnership portal that publishes solicitations, Broad Agency Announcements, small-business opportunities, and points of contact for working with DTRA.
  name: DTRA Doing Business
  slug: defense-threat-reduction-agency-business
- description: Online portal that publishes records released under the Freedom of Information Act and frequently requested documents.
  name: DTRA FOIA Reading Room
  slug: defense-threat-reduction-agency-foia
artifact_total: 8
common:
- group: commercial
  href: https://artifacts.apis.io/defense-threat-reduction-agency/plans/defense-threat-reduction-agency-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/defense-threat-reduction-agency-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/defense-threat-reduction-agency/rate-limits/defense-threat-reduction-agency-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/defense-threat-reduction-agency-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/defense-threat-reduction-agency/finops/defense-threat-reduction-agency-finops.yml
  title: ''
  type: FinOps
  url: finops/defense-threat-reduction-agency-finops.yml
- group: auth
  href: https://artifacts.apis.io/defense-threat-reduction-agency/security/defense-threat-reduction-agency-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/defense-threat-reduction-agency-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/defense-threat-reduction-agency
- group: company
  title: ''
  type: Website
  url: https://www.dtra.mil
- group: company
  title: ''
  type: News
  url: https://www.dtra.mil/News
- group: operate
  title: ''
  type: ContactUs
  url: https://www.dtra.mil/Contact-Us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.dtra.mil/Privacy-and-Security
- group: other
  title: ''
  type: FOIA
  url: https://www.dtra.mil/FOIA
created: '2024-12-03'
description: The Defense Threat Reduction Agency (DTRA) is the U.S. Department of Defense combat support agency that counters and deters weapons of mass destruction (WMD) and improvised threats. DTRA leads the chemical, biological, radiological, nuclear, and high-yield explosive (CBRNE) mission for DoD and supports the Cooperative Threat Reduction (CTR) Program with partner nations. Public-facing surfaces include the DTRA website, the DTRA Information Analysis Center (DTRIAC) for technical reports, the DTRA Mission Network public information, and small-business and broad-agency-announcement procurement portals. DTRA does not publish a general-purpose developer API; partner systems interact through controlled, government-to-government channels.
finops:
- has_sources: false
  method: generated
  name: Defense Threat Reduction Agency Finops
  primary_unit: request
  service_category: API
  slug: defense-threat-reduction-agency-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/defense-threat-reduction-agency.png
layout: provider
modified: '2026-04-28'
name: Defense Threat Reduction Agency
nav: Providers
network: true
overview: 'Defense Threat Reduction Agency is listed with 4 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include CBRNE, Counter-WMD, Defense, Department of Defense, and DTRA.


  Defense Threat Reduction Agency''s developer surface includes product news and 9 more developer resources.'
plans:
- name: Defense Threat Reduction Agency Plans Pricing
  plan_count: 3
  slug: defense-threat-reduction-agency-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 5
  name: Defense Threat Reduction Agency Rate Limits
  slug: defense-threat-reduction-agency-rate-limits
score:
  band: emerging
  composite: 11.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.95
      facet: regulatory
      mean: 13.3
      score: 7.0
      weight: 0.15
    base: 12.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.25
  coverage:
    artifact_dirs: 6
    catalog_earned: 41.0
    catalog_earned_first_party: 0.0
    catalog_gap: 74.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 64.3
    operational_transparency: 7.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 11.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 7.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/defense-threat-reduction-agency/defense-threat-reduction-agency-2026-06-20T175842.png
security:
- kind: domain-security
  name: Defense Threat Reduction Agency Domain Security
  slug: defense-threat-reduction-agency-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: defense-threat-reduction-agency
tags:
- CBRNE
- Counter-WMD
- Defense
- Department of Defense
- DTRA
- Federal Government
- National Security
- Threat Reduction
website: https://www.dtra.mil
---
