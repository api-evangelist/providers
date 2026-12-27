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
api_count: 0
artifact_total: 20
common:
- group: commercial
  href: https://artifacts.apis.io/u-s-access-board/plans/u-s-access-board-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/u-s-access-board-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/u-s-access-board/rate-limits/u-s-access-board-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/u-s-access-board-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/u-s-access-board/finops/u-s-access-board-finops.yml
  title: ''
  type: FinOps
  url: finops/u-s-access-board-finops.yml
- group: auth
  href: https://artifacts.apis.io/u-s-access-board/security/u-s-access-board-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/u-s-access-board-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/atbcb
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/us-access-board
- group: company
  title: ''
  type: Website
  url: https://www.access-board.gov/
- group: company
  title: ''
  type: About
  url: https://www.access-board.gov/about/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.access-board.gov/guidance.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.access-board.gov/about/policy/
- group: design
  title: ''
  type: Vocabulary
  url: https://raw.githubusercontent.com/api-evangelist/u-s-access-board/refs/heads/main/vocabulary/u-s-access-board-vocabulary.yaml
- group: design
  title: ''
  type: JSONLD
  url: https://raw.githubusercontent.com/api-evangelist/u-s-access-board/refs/heads/main/json-ld/u-s-access-board-context.jsonld
- group: company
  title: ''
  type: Blog
  url: https://www.access-board.gov/news/
created: '2024-11-20'
description: The U.S. Access Board is an independent federal agency that promotes equality for people with disabilities through the development of accessibility guidelines and standards. The Board develops criteria for accessibility in the built environment, transportation, communication, and information and communication technology (ICT). It enforces the Architectural Barriers Act (ABA) for federally funded facilities and provides technical assistance, training, and guidance documents to help organizations implement accessibility requirements under the Americans with Disabilities Act (ADA) and Section 508 of the Rehabilitation Act.
features:
- description: Minimum accessibility guidelines for places of public accommodation, commercial facilities, and state and local government facilities under the Americans with Disabilities Act.
  name: ADA Accessibility Standards
- description: Technical and functional requirements for information and communication technology procured or developed by federal agencies under Section 508 of the Rehabilitation Act.
  name: Section 508 ICT Standards
- description: Accessibility requirements for telecommunications equipment and customer premises equipment manufacturers under the Telecommunications Act.
  name: Section 255 Guidelines
- description: Accessibility standards for facilities designed, built, altered, or leased with federal funds under the Architectural Barriers Act.
  name: ABA Standards
- description: Free technical assistance through webinars, training sessions, and direct responses to accessibility questions from designers, builders, and individuals with disabilities.
  name: Technical Assistance
- description: Comprehensive guidance documents, animations, and technical aids explaining how to apply accessibility standards in practice.
  name: Guidance Documents
finops:
- has_sources: false
  method: generated
  name: U.S. Access Board Finops
  primary_unit: request
  service_category: API
  slug: u-s-access-board-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/u-s-access-board.png
integrations:
- description: GSA-administered government-wide IT accessibility program that implements Section 508 Standards and provides guidance and tools for federal agencies.
  name: Section508.gov
- description: Web Content Accessibility Guidelines developed by W3C, harmonized with Section 508 ICT Standards for web and software accessibility.
  name: WCAG
- description: European accessibility standard for ICT products and services, harmonized with Section 508 to facilitate international procurement.
  name: European EN 301 549
- description: Standards issued by the DOJ and DOT that incorporate Access Board ADA guidelines and apply them to specific regulated entities.
  name: ADA Standards for Accessible Design
jsonld:
- class_count: 5
  name: U S Access Board Context
  property_count: 21
  slug: u-s-access-board-context
layout: provider
modified: '2026-07-25'
name: U.S. Access Board
nav: Providers
network: true
overview: 'U.S. Access Board is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Federal Government, Accessibility, Disability, Standards, and Built Environment.


  The U.S. Access Board catalog on APIs.io includes 1 JSON-LD context.


  U.S. Access Board''s developer surface includes getting-started guide, engineering blog, and 11 more developer resources.'
plans:
- name: U.S. Access Board Plans Pricing
  plan_count: 3
  slug: u-s-access-board-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 5
  name: U.S. Access Board Rate Limits
  slug: u-s-access-board-rate-limits
score:
  band: emerging
  composite: 18.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.08
      facet: regulatory
      mean: 13.3
      score: 12.8
      weight: 0.15
    base: 18.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.08
  coverage:
    artifact_dirs: 10
    catalog_earned: 48.5
    catalog_earned_first_party: 0.0
    catalog_gap: 66.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 13.6
    contract_quality: 17.5
    developer_ergonomics: 14.0
    discoverability: 48.2
    operational_transparency: 11.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 18.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 12.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/u-s-access-board/u-s-access-board-2026-06-20T195910.png
security:
- kind: domain-security
  name: U.S. Access Board Domain Security
  slug: u-s-access-board-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: u-s-access-board
tags:
- Federal Government
- Accessibility
- Disability
- Standards
- Built Environment
- Transportation
use_cases:
- description: Federal agencies use Section 508 Standards to ensure that ICT they procure or develop is accessible to employees and members of the public with disabilities.
  name: Federal ICT Procurement
- description: Architects, builders, and facility managers use ADA and ABA Standards to design and construct accessible facilities.
  name: Building Accessibility Compliance
- description: Telecommunications manufacturers use Section 255 Guidelines to build accessible telecommunications equipment and customer premises equipment.
  name: Telecommunications Accessibility
- description: Transportation engineers and municipalities use PROWAG guidelines for designing accessible pedestrian facilities, including crosswalks, curb ramps, and shared-use paths.
  name: Public Right-of-Way Design
- description: Organizations attend Access Board training and webinars to learn how to implement accessibility requirements across built environments and technology systems.
  name: Accessibility Training
website: https://www.access-board.gov/
---
