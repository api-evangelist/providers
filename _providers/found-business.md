---
access_model:
  confidence: low
  gated_conflict: 'x-api-posture: private but 5 published API entries'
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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 40.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Free business checking with a Mastercard business debit card, team cards with spend controls, check and cash deposits, wires, check payments, contractor payments, and sub-accounts. App feature only; n
  name: Found Banking
  slug: found-banking
- description: Automatic expense and income tracking, custom rules and tags, receipt scanning, importing external transactions, and financial reports. App feature only; no public API is documented.
  name: Found Bookkeeping
  slug: found-bookkeeping
- description: Real-time tax estimates with automatic tax savings set-aside, automatic write-offs, tax form generation, mileage tracking, and quarterly federal tax payments from the app (Schedule C filers on the Fou
  name: Found Taxes
  slug: found-taxes
- description: Create and send invoices, track their status, and get paid directly into the Found account, with invoice income flowing into bookkeeping and tax estimates. App feature only; no public API is documente
  name: Found Invoicing
  slug: found-invoicing
- description: Unlimited contractor payments with no per-contractor fees, flexible payment methods, W-9 collection, and free 1099-NEC generation and filing. App feature only; no public API is documented.
  name: Found Contractor Management
  slug: found-contractors
artifact_total: 13
collections:
- collection_type: open
  name: Found
  slug: open-found-business
common:
- group: auth
  href: https://artifacts.apis.io/found-business/security/found-business-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/found-business-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/found-business/security/found-business-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/found-business-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/found-business/security/found-business-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/found-business-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/foundforbusiness
- group: company
  title: ''
  type: Website
  url: https://found.com/
- group: docs
  title: ''
  type: Documentation
  url: https://found.com/help
- group: commercial
  href: https://artifacts.apis.io/found-business/plans/found-business-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/found-business-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/found-business/rate-limits/found-business-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/found-business-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/found-business/finops/found-business-finops.yml
  title: ''
  type: FinOps
  url: finops/found-business-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://found.com/resources
- group: other
  href: https://artifacts.apis.io/found-business/compliance/found-business-compliance.yml
  title: ''
  type: Attestations
  url: compliance/found-business-compliance.yml
- group: docs
  title: ''
  type: Documentation
  url: https://found.com/help/getting-started/who-is-found-for
created: '2026-06-20'
description: Found is a fintech business-banking app for the self-employed, freelancers, and sole proprietors that combines a free business checking account (banking services provided by Lead Bank, Member FDIC) with built-in bookkeeping, real-time tax estimates and payments, invoicing, and contractor management. As of the 2026-06-20 review Found exposes no public or partner developer API; the surfaces below are documented as in-app product features, not programmatic APIs.
finops:
- has_sources: true
  method: generated
  name: Found Finops
  primary_unit: ''
  service_category: Financial Services
  slug: found-business-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/found-business.png
layout: provider
mcp_servers:
- description: Remote MCP server at my.found.com over HTTP.
  name: Found MCP Server
  slug: found-business
modified: '2026-06-20'
name: Found
nav: Providers
network: true
overview: 'Found publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Banking, Bookkeeping, Taxes, and 2 more. Tagged areas include Fintech, Business Banking, Bookkeeping, Tax, and Self-Employed.


  Found''s developer surface includes documentation, engineering blog, and 10 more developer resources.'
plans:
- name: Found Plans Pricing
  plan_count: 3
  slug: found-business-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 0
  name: Found Rate Limits
  slug: found-business-rate-limits
score:
  band: emerging
  composite: 21.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.6
      facet: regulatory
      mean: 20.4
      score: 16.4
      weight: 0.15
    base: 21.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.33
  coverage:
    artifact_dirs: 16
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 33.2
    developer_ergonomics: 11.6
    discoverability: 66.7
    operational_transparency: 9.5
  previous_composite: 21.3
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 16.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/found-business/found-business-2026-06-20T181457.png
security:
- kind: domain-security
  name: Found Domain Security
  slug: found-business-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Found Vulnerability Disclosure
  slug: found-business-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Found Trust Center
  slug: found-business-trust-center
  summary_line: SOC 2, PCI DSS
slug: found-business
tags:
- Fintech
- Business Banking
- Bookkeeping
- Tax
- Self-Employed
- Banking
- Payments
- Small Business
website: https://found.com/
---
