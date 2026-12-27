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
api_count: 1
apis:
- description: API for The Deployer platform, documented at the developer portal.
  name: The Deployer API
  slug: the-deployer-api
artifact_total: 4
common:
- group: operate
  href: https://artifacts.apis.io/thedploy-com/changelog/thedploy-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/thedploy-com-changelog.yml
- group: auth
  title: ''
  type: Security
  url: https://thedploy.com/vulnerability-disclosure.html
- group: auth
  href: https://artifacts.apis.io/thedploy-com/well-known/thedploy-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/thedploy-com-security.txt
- group: agent
  href: https://artifacts.apis.io/thedploy-com/well-known/thedploy-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/thedploy-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/thedploy-com/hosts/thedploy-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/thedploy-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/thedploy-com/vendors/thedploy-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/thedploy-com-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://portal.thedploy.com/docs/getting-started/what-is-the-deployer
- group: auth
  href: https://artifacts.apis.io/thedploy-com/security/thedploy-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/thedploy-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/thedploy-com/security/thedploy-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/thedploy-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/thedploy-com/security/thedploy-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/thedploy-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://thedploy.com/
- group: docs
  title: ''
  type: Documentation
  url: https://portal.thedploy.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://thedploy.com/pricing.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://thedploy.com/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://thedploy.com/privacy.html
coverage:
  checked: '2026-11-26'
  detail: Documentation is public but no machine‑readable OpenAPI, AsyncAPI, GraphQL or gRPC spec was found.
  evidence:
  - status: 200
    url: https://portal.thedploy.com/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-25'
description: The Deployer provides a platform that enables small engineering teams to deploy and operate applications directly in their own cloud accounts across AWS, GCP, Azure, and DigitalOcean. It is founder‑led, based in India, and offers transparent pricing, security disclosures, and extensive documentation for self‑service deployment without a proprietary runtime.
image: https://thedploy.com/assets/brand/og-default.png
layout: provider
modified: '2026-11-25'
name: The Deployer
nav: Providers
network: true
overview: 'The Deployer is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Cloud, Deployment, DevOps, Software-as-a-Service, and Automation.


  The Deployer''s developer surface includes changelog, getting-started guide, documentation, pricing, and 11 more developer resources.'
random_paper: 37
score:
  band: emerging
  composite: 22.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.88
      facet: regulatory
      mean: 15.1
      score: 27.6
      weight: 0.15
    base: 20.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.32
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 67.9
    operational_transparency: 23.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: The Deployer Domain Security
  slug: thedploy-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: The Deployer Vulnerability Disclosure
  slug: thedploy-com-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: The Deployer Trust Center
  slug: thedploy-com-trust-center
  summary_line: trust center published
slug: thedploy-com
tags:
- Cloud
- Deployment
- DevOps
- Software-as-a-Service
- Automation
website: https://thedploy.com/
---
