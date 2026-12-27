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
api_count: 3
apis:
- description: Public-facing presence of the Defense Intelligence Agency, providing organizational information, leadership, careers, news, and links to mission-specific programs. The website is the primary public su
  name: Defense Intelligence Agency Website
  slug: defense-intelligence-agency-website
- description: Online portal that publishes records released under the Freedom of Information Act, including frequently requested documents and declassified materials. Researchers can browse and download released re
  name: Defense Intelligence Agency FOIA Reading Room
  slug: defense-intelligence-agency-foia
- description: A policy analytics platform led by DIA in partnership with the Office of the Undersecretary of Defense for Intelligence and Security that ingests, normalizes, and searches tens of thousands of DoD pol
  name: Defense Intelligence Agency GAMECHANGER
  slug: defense-intelligence-agency-gamechanger
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/defense-intelligence-agency/plans/defense-intelligence-agency-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/defense-intelligence-agency-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/defense-intelligence-agency/rate-limits/defense-intelligence-agency-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/defense-intelligence-agency-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/defense-intelligence-agency/finops/defense-intelligence-agency-finops.yml
  title: ''
  type: FinOps
  url: finops/defense-intelligence-agency-finops.yml
- group: auth
  href: https://artifacts.apis.io/defense-intelligence-agency/security/defense-intelligence-agency-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/defense-intelligence-agency-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Defense-Intelligence-Agency
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/defense-intelligence-agency
- group: company
  title: ''
  type: Website
  url: https://www.dia.mil
- group: company
  title: ''
  type: Careers
  url: https://www.dia.mil/Careers
- group: company
  title: ''
  type: News
  url: https://www.dia.mil/News
- group: other
  title: ''
  type: FOIA
  url: https://www.dia.mil/FOIA
- group: operate
  title: ''
  type: ContactUs
  url: https://www.dia.mil/Contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.dia.mil/Privacy
created: '2024-12-03'
description: The Defense Intelligence Agency (DIA) is the U.S. Department of Defense combat support agency that produces, analyzes, and disseminates military intelligence on foreign militaries and operating environments to support warfighters, defense planners, and national-security policymakers. As an intelligence agency, DIA does not publish a general-purpose public API; its developer-facing surface is largely internal or restricted to the Intelligence Community. Public touchpoints include the GAMECHANGER policy analytics initiative, the DIA FOIA reading room, public news and article feeds, and procurement and recruiting portals.
finops:
- has_sources: false
  method: generated
  name: Defense Intelligence Agency Finops
  primary_unit: request
  service_category: API
  slug: defense-intelligence-agency-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/defense-intelligence-agency.png
layout: provider
modified: '2026-04-28'
name: Defense Intelligence Agency
nav: Providers
network: true
overview: 'Defense Intelligence Agency is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Defense, Department of Defense, DIA, Federal Government, and Intelligence.


  Defense Intelligence Agency''s developer surface includes product news and 11 more developer resources.'
plans:
- name: Defense Intelligence Agency Plans Pricing
  plan_count: 3
  slug: defense-intelligence-agency-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 5
  name: Defense Intelligence Agency Rate Limits
  slug: defense-intelligence-agency-rate-limits
score:
  band: emerging
  composite: 12.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.78
      facet: regulatory
      mean: 13.3
      score: 8.1
      weight: 0.15
    base: 12.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.04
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
    operational_transparency: 11.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 12.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 8.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/defense-intelligence-agency/defense-intelligence-agency-2026-06-20T175838.png
security:
- kind: domain-security
  name: Defense Intelligence Agency Domain Security
  slug: defense-intelligence-agency-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: defense-intelligence-agency
tags:
- Defense
- Department of Defense
- DIA
- Federal Government
- Intelligence
- Military Intelligence
- National Security
website: https://www.dia.mil
---
