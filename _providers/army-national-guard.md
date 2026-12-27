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
api_count: 2
apis:
- description: The Army National Guard Recruiting API provides access to job listings, Military Occupational Specialties (MOS), unit locations, and recruiter contact information for prospective members interested in
  name: Army National Guard Recruiting API
  slug: recruiting-api
- description: 'The Freedom of Information Act (FOIA) portal for the Army National Guard and National Guard Bureau provides a mechanism for submitting FOIA requests, tracking request status, and accessing previously '
  name: Army National Guard FOIA Portal
  slug: foia-api
artifact_total: 18
common:
- group: commercial
  href: https://artifacts.apis.io/army-national-guard/plans/army-national-guard-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/army-national-guard-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/army-national-guard/rate-limits/army-national-guard-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/army-national-guard-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/army-national-guard/finops/army-national-guard-finops.yml
  title: ''
  type: FinOps
  url: finops/army-national-guard-finops.yml
- group: auth
  href: https://artifacts.apis.io/army-national-guard/security/army-national-guard-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/army-national-guard-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/army-national-guard
- group: start
  title: Army National Guard Website
  type: Portal
  url: https://www.nationalguard.mil/
- group: docs
  title: Resources
  type: Documentation
  url: https://www.nationalguard.mil/Resources/
- group: build
  title: Army Guard GitHub Organization
  type: GitHubOrganization
  url: https://github.com/armyguard
- group: commercial
  title: Web Policy and Terms
  type: TermsOfService
  url: https://www.nationalguard.mil/About/Web-Policy/
- group: commercial
  title: Privacy Policy
  type: PrivacyPolicy
  url: https://www.nationalguard.mil/About/Web-Policy/
created: '2024-12-03'
description: The Army National Guard is a reserve component of the United States Army that serves both the nation and individual states in times of need. Operating under the dual authority of the federal government and the fifty state governors, the Army National Guard provides trained and ready soldiers for overseas military operations, domestic disaster relief, homeland security, and civil support missions. Its primary data and digital services are focused on recruiting, career management, benefits administration, and public outreach. The National Guard Bureau (NGB) coordinates federal operations and maintains administrative systems under Title 10 and Title 32 of the United States Code.
features:
- description: GoArmyGuard.com and the main recruiting portal allow prospective soldiers to search job listings by MOS, state, and skill, and connect with local recruiters.
  name: Recruiting Portal
- description: Online submission and tracking system for Freedom of Information Act requests to the National Guard Bureau and Army National Guard.
  name: FOIA Request System
- description: Current soldiers access pay, benefits, training records, and deployment orders through the Army self-service portal integrated with the National Guard.
  name: Soldier Self-Service Portal
- description: Public-facing tool allowing citizens to find Army National Guard units and armory locations in their state or territory.
  name: Unit Locator
finops:
- has_sources: false
  method: generated
  name: Army National Guard Finops
  primary_unit: request
  service_category: API
  slug: army-national-guard-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/army-national-guard.png
integrations:
- description: Army National Guard job listings integrate with USAJobs.gov, the federal government's official employment site, for civil service and technician positions.
  name: USA Jobs
- description: Integration with the Army's official benefits counseling portal (myarmybenefits.us.army.mil) for National Guard member benefits information.
  name: MyArmyBenefits
- description: Training management system used by the National Guard to manage soldier training requirements and school seat reservations.
  name: Army Training Requirements and Resources System (ATRRS)
- description: Financial management integration for National Guard pay, travel reimbursement, and benefits payments processed through DFAS.
  name: Defense Finance and Accounting Service (DFAS)
layout: provider
modified: '2026-04-19'
name: Army National Guard
nav: Providers
network: true
overview: 'Army National Guard is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Federal Government, Military, Defense, and National Guard.


  Army National Guard''s developer surface includes developer portal, documentation, and 8 more developer resources.'
plans:
- name: Army National Guard Plans Pricing
  plan_count: 3
  slug: army-national-guard-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 5
  name: Army National Guard Rate Limits
  slug: army-national-guard-rate-limits
score:
  band: emerging
  composite: 15.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.39
      facet: regulatory
      mean: 13.3
      score: 10.7
      weight: 0.15
    base: 15.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.27
  coverage:
    artifact_dirs: 6
    catalog_earned: 38.0
    catalog_earned_first_party: 0.0
    catalog_gap: 77.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 57.1
    operational_transparency: 11.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 15.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/army-national-guard/army-national-guard-2026-06-20T172436.png
security:
- kind: domain-security
  name: Army National Guard Domain Security
  slug: army-national-guard-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: army-national-guard
tags:
- Federal Government
- Military
- Defense
- National Guard
use_cases:
- description: Recruiters and prospective enlistees use the recruiting portal to search available MOS positions, explore benefits, and initiate the enlistment process.
  name: Recruit Prospective Soldiers
- description: Journalists, researchers, and citizens submit Freedom of Information Act requests for Army National Guard records and documents.
  name: Submit FOIA Requests
- description: Citizens and emergency managers find local National Guard units and armory locations for community engagement or emergency coordination.
  name: Locate National Guard Units
- description: Soldiers and their families access information on benefits including education assistance (Montgomery GI Bill), healthcare (TRICARE), and retirement benefits.
  name: Access Soldier Benefits Information
website: https://www.nationalguard.mil/
---
