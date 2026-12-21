---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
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
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-20'
api_count: 3
apis:
- description: REST API for managing Cox customer accounts, including service subscriptions, billing information, user profiles, and service feature configuration for broadband, cable TV, and phone services.
  name: Cox Account Management API
  slug: cox-account-management-api
- description: REST API providing network diagnostic tools for Cox broadband subscribers, enabling troubleshooting of connectivity issues, signal level monitoring, equipment status checks, and service health assessm
  name: Cox Network Diagnostics API
  slug: cox-network-diagnostics-api
- description: REST API for Cox Business customers to manage voice, internet, and cloud connectivity services, including configuration of business phone systems, bandwidth management, and cloud networking options.
  name: Cox Business Services API
  slug: cox-business-services-api
artifact_total: 8
common:
- group: auth
  href: https://artifacts.apis.io/cox/security/cox-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/cox-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/cox/security/cox-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cox-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.cox.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.cox.com/business/support/home.html
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/CoxCommunications
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/cox-communications-inc.
- group: company
  title: ''
  type: Blog
  url: https://newsroom.cox.com/home
- group: commercial
  title: ''
  type: Pricing
  url: https://www.cox.com/business/pricing.html
- group: operate
  title: ''
  type: StatusPage
  url: https://statusgator.com/services/cox-communications
- group: other
  title: ''
  type: X
  url: https://x.com/CoxComm
- group: commercial
  href: https://artifacts.apis.io/cox/plans/cox-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cox-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/cox/rate-limits/cox-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cox-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cox/finops/cox-finops.yml
  title: ''
  type: FinOps
  url: finops/cox-finops.yml
created: '2026-06-13'
description: Cox Communications is a leading American telecommunications provider offering broadband internet, cable TV, and phone services for residential and business customers. Cox provides REST APIs for account management, service configuration, network diagnostics, and customer portal integrations across its broadband, cable television, and voice service platforms.
finops:
- has_sources: false
  method: generated
  name: Cox Communications Finops
  primary_unit: ''
  service_category: ''
  slug: cox-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cox.png
layout: provider
modified: '2026-06-13'
name: Cox Communications
nav: Providers
network: true
overview: 'Cox Communications is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Telecommunications, Broadband, Cable TV, Internet, and Phone.


  Cox Communications'' developer surface includes documentation, engineering blog, pricing, and 10 more developer resources.'
plans:
- name: Cox Communications Plans Pricing
  plan_count: 5
  slug: cox-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 0
  name: Cox Communications Rate Limits
  slug: cox-rate-limits
score:
  band: emerging
  composite: 15.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.2
      facet: regulatory
      mean: 20.4
      score: 12.4
      weight: 0.15
    base: 16.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.22
  coverage:
    artifact_dirs: 9
    catalog_earned: 43.0
    catalog_earned_first_party: 0.0
    catalog_gap: 72.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.3
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 78.6
    operational_transparency: 28.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 14.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 12.4
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Cox Communications Domain Security
  slug: cox-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Cox Communications Vulnerability Disclosure
  slug: cox-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: cox
tags:
- Telecommunications
- Broadband
- Cable TV
- Internet
- Phone
- Account Management
- Network Diagnostics
website: https://www.cox.com
---
