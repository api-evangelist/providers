---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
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
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
  score: 2.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Opendoor for Agents is the partner program that lets licensed real-estate agents submit clients to Opendoor for a cash offer, list Opendoor-owned inventory, and earn referral commissions. Integration '
  name: Opendoor for Agents
  slug: opendoor-for-agents
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/opendoor/plans/opendoor-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/opendoor-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/opendoor/rate-limits/opendoor-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/opendoor-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/opendoor/finops/opendoor-finops.yml
  title: ''
  type: FinOps
  url: finops/opendoor-finops.yml
- group: auth
  href: https://artifacts.apis.io/opendoor/security/opendoor-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/opendoor-domain-security.yml
- group: company
  title: Opendoor Website
  type: Website
  url: https://www.opendoor.com
- group: company
  title: About Opendoor
  type: About
  url: https://www.opendoor.com/about
- group: company
  title: Opendoor for Agents
  type: Partners
  url: https://www.opendoor.com/agents
- group: other
  title: Opendoor Exclusives
  type: Product
  url: https://www.opendoor.com/exclusives
- group: company
  title: Opendoor Articles
  type: Blog
  url: https://www.opendoor.com/articles
- group: operate
  title: Opendoor Help Center
  type: Support
  url: https://www.opendoor.com/help
- group: company
  title: Opendoor Investor Relations
  type: InvestorRelations
  url: https://investor.opendoor.com
- group: company
  title: Opendoor Careers
  type: Careers
  url: https://www.opendoor.com/careers
- group: build
  title: Opendoor Labs on GitHub
  type: GitHubOrganization
  url: https://github.com/opendoor-labs
- group: commercial
  title: Opendoor Terms of Service
  type: TermsOfService
  url: https://www.opendoor.com/terms-of-service
- group: commercial
  title: Opendoor Privacy Policy
  type: PrivacyPolicy
  url: https://www.opendoor.com/privacy
- group: other
  title: Opendoor on X
  type: X
  url: https://x.com/Opendoor
- group: company
  title: Opendoor on Facebook
  type: Facebook
  url: https://www.facebook.com/Opendoor
- group: company
  title: Opendoor on LinkedIn
  type: LinkedIn
  url: https://www.linkedin.com/company/opendoor
- group: company
  title: Opendoor on Instagram
  type: Instagram
  url: https://www.instagram.com/opendoor
- group: other
  href: https://artifacts.apis.io/opendoor/privacy/opendoor-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/opendoor-privacy-policy.yml
created: '2024-01-01'
description: Opendoor is an iBuyer that lets U.S. homeowners request a near-instant cash offer on their home, sell directly to Opendoor, list with Opendoor through its agent network, or browse off-market inventory via Opendoor Exclusives. Founded in 2014 and publicly traded on NASDAQ as OPEN, the company runs buying, renovation, listing, and resale at scale and partners with third-party agents and brokerages through its Opendoor for Agents program and Opendoor Exclusives marketplace. Opendoor does not publish a self-serve public developer portal or open REST API; partner and agent integrations are arranged directly through Opendoor's business development and partnerships teams. This profile documents what is publicly findable on Opendoor's partner-facing surfaces.
finops:
- has_sources: false
  method: generated
  name: Opendoor Finops
  primary_unit: ''
  service_category: API
  slug: opendoor-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/opendoor.png
layout: provider
modified: '2026-07-25'
name: Opendoor
nav: Providers
network: true
overview: 'Opendoor is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Agents, Cash Offer, Exclusives, Homes, and iBuyer.


  Opendoor''s developer surface includes engineering blog, support, and 18 more developer resources.'
plans:
- name: Opendoor Plans Pricing
  plan_count: 1
  slug: opendoor-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 2
  name: Opendoor Rate Limits
  slug: opendoor-rate-limits
score:
  band: emerging
  composite: 17.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 18.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.69
  coverage:
    artifact_dirs: 10
    catalog_earned: 36.0
    catalog_earned_first_party: 0.0
    catalog_gap: 79.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 64.3
    operational_transparency: 9.5
  previous_composite: 17.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/opendoor/opendoor-2026-06-20T190956.png
security:
- kind: domain-security
  name: Opendoor Domain Security
  slug: opendoor-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: opendoor
tags:
- Agents
- Cash Offer
- Exclusives
- Homes
- iBuyer
- Listings
- Partners
- Real Estate
website: https://www.opendoor.com
---
