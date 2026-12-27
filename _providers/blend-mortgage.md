---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Enterprise · Self-serve signup
  onboarding: self-serve
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 25
  human_in_the_loop: 1
  name: Blend Agentic Access
  operation_count: 52
  slug: blend-mortgage-agentic-access
  summary_line: 52 operations · 25 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.blendlabs.com
  baseurl_source: declared
  description: Borrowers, coborrowers, realtors, employers, incomes, and positions.
  name: Blend Borrowers & Parties API
  slug: blend-mortgage-borrowers-parties-api
- baseURL: https://api.blendlabs.com
  baseurl_source: declared
  description: Closings, packages, eNotes, and RON sessions.
  name: Blend Closings & eSignature API
  slug: blend-mortgage-closings-esignature-api
- baseURL: https://api.blendlabs.com
  baseurl_source: declared
  description: Consumer lending, account opening, and deposit account applications.
  name: Blend Consumer Lending & Deposit API
  slug: blend-mortgage-consumer-lending-deposit-api
- baseURL: https://api.blendlabs.com
  baseurl_source: declared
  description: Documents, disclosures, tax transcripts, and loan file export.
  name: Blend Documents & Disclosures API
  slug: blend-mortgage-documents-disclosures-api
- baseURL: https://api.blendlabs.com
  baseurl_source: declared
  description: Event notifications and event status.
  name: Blend Events & Webhooks API
  slug: blend-mortgage-events-webhooks-api
- baseURL: https://api.blendlabs.com
  baseurl_source: declared
  description: Borrower tasks and conditions.
  name: Blend Follow-ups API
  slug: blend-mortgage-follow-ups-api
- baseURL: https://api.blendlabs.com
  baseurl_source: declared
  description: Create and manage mortgage (home lending) applications.
  name: Blend Home Lending Applications API
  slug: blend-mortgage-home-lending-applications-api
- baseURL: https://api.blendlabs.com
  baseurl_source: declared
  description: Lender users and application assignments.
  name: Blend Lenders & Assignments API
  slug: blend-mortgage-lenders-assignments-api
- baseURL: https://api.blendlabs.com
  baseurl_source: declared
  description: Apply a priced product to a loan.
  name: Blend Products & Pricing API
  slug: blend-mortgage-products-pricing-api
- baseURL: https://api.blendlabs.com
  baseurl_source: declared
  description: Reporting and analytics datasets.
  name: Blend Reporting API
  slug: blend-mortgage-reporting-api
artifact_total: 28
collections:
- collection_type: open
  name: Blend Public Borrowers & Parties API
  slug: open-blend-mortgage-borrowers-parties-api
- collection_type: open
  name: Blend Public Borrowers & Parties Closings & eSignature API
  slug: open-blend-mortgage-closings-esignature-api
- collection_type: open
  name: Blend Public Borrowers & Parties Consumer Lending & Deposit API
  slug: open-blend-mortgage-consumer-lending-deposit-api
- collection_type: open
  name: Blend Public Borrowers & Parties Documents & Disclosures API
  slug: open-blend-mortgage-documents-disclosures-api
- collection_type: open
  name: Blend Public Borrowers & Parties Events & Webhooks API
  slug: open-blend-mortgage-events-webhooks-api
- collection_type: open
  name: Blend Public Borrowers & Parties Follow-ups API
  slug: open-blend-mortgage-follow-ups-api
- collection_type: open
  name: Blend Public Borrowers & Parties Home Lending Applications API
  slug: open-blend-mortgage-home-lending-applications-api
- collection_type: open
  name: Blend Public Borrowers & Parties Lenders & Assignments API
  slug: open-blend-mortgage-lenders-assignments-api
- collection_type: open
  name: Blend Public Borrowers & Parties Products & Pricing API
  slug: open-blend-mortgage-products-pricing-api
- collection_type: open
  name: Blend Public Borrowers & Parties Reporting API
  slug: open-blend-mortgage-reporting-api
- collection_type: open
  name: Blend Public API
  slug: open-blend-mortgage
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://blend.com/feed/
- group: other
  href: https://artifacts.apis.io/blend-mortgage/capabilities/blend-mortgage-capability-edges.yml
  title: Blend Business Capability Map
  type: CapabilityMap
  url: capabilities/blend-mortgage-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/blend-mortgage/agentic-access/blend-mortgage-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/blend-mortgage-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/blend-mortgage/security/blend-mortgage-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/blend-mortgage-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/blend-mortgage/authentication/blend-mortgage-authentication.yml
  title: ''
  type: Authentication
  url: authentication/blend-mortgage-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/blendlabs-inc-
- group: company
  title: ''
  type: Website
  url: https://blend.com
- group: docs
  title: ''
  type: Documentation
  url: https://developers.blend.com/blend
- group: docs
  title: ''
  type: APIReference
  url: https://developers.blend.com/blend/reference
- group: start
  title: ''
  type: SignUp
  url: https://developers.blend.com/blend/docs/blend-api-quick-start-guide
- group: company
  title: ''
  type: Blog
  url: https://blend.com/blog
- group: commercial
  href: https://artifacts.apis.io/blend-mortgage/plans/blend-mortgage-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/blend-mortgage-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/blend-mortgage/rate-limits/blend-mortgage-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/blend-mortgage-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/blend-mortgage/finops/blend-mortgage-finops.yml
  title: ''
  type: FinOps
  url: finops/blend-mortgage-finops.yml
created: '2026-07-04'
description: Blend (Blend Labs) is a cloud digital-lending and account-opening platform for banks, credit unions, and mortgage lenders. Its Builder platform powers consumer-facing origination for mortgage (home lending), consumer lending (home equity, personal loans, credit cards, auto), and deposit account opening. The Blend Public API is a documented REST surface (developers.blend.com) that lets lenders and their technology partners create and manage lending applications, borrowers/parties, documents and disclosures, pricing, closings and eSignature packages, follow-ups (tasks), assignments, and webhook event notifications, and to export industry-standard loan files (Fannie Mae 3.2, MISMO 3.3.1/3.4) into a loan origination system (LOS). API access is credential-gated - tokens are issued to Blend customers and certified integration partners rather than through open self-service signup.
finops:
- has_sources: true
  method: generated
  name: Blend Finops
  primary_unit: ''
  service_category: Financial Services and Lending Platform
  slug: blend-mortgage-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/blend-mortgage.png
layout: provider
modified: '2026-10-06'
name: Blend
nav: Providers
network: true
overview: 'Blend publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Borrowers & Parties API, Closings & eSignature API, Consumer Lending & Deposit API, and 7 more. Tagged areas include Digital Lending, Mortgage, Consumer Lending, Account Opening, and Fintech.


  The Blend catalog on APIs.io includes 1 Spectral governance ruleset.


  Blend''s developer surface includes authentication, documentation, API reference, signup flow, engineering blog, and 9 more developer resources.'
plans:
- name: Blend Plans Pricing
  plan_count: 3
  slug: blend-mortgage-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 3
  name: Blend Rate Limits
  slug: blend-mortgage-rate-limits
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Blend API Rules
  rule_count: 62
  severity_counts:
    error: 59
    hint: 0
    info: 1
    warn: 2
  slug: blend-mortgage-rules
score:
  band: thin
  composite: 29.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.98
      facet: regulatory
      mean: 20.4
      score: 7.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 31.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.16
  coverage:
    artifact_dirs: 17
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 13.6
    contract_quality: 52.0
    developer_ergonomics: 31.4
    discoverability: 66.1
    operational_transparency: 7.1
  previous_composite: 29.2
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 7.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/blend-mortgage/blend-mortgage-2026-07-25T203309.png
security:
- kind: authentication
  name: Blend Authentication
  slug: blend-mortgage-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Blend Domain Security
  slug: blend-mortgage-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: blend-mortgage
tags:
- Digital Lending
- Mortgage
- Consumer Lending
- Account Opening
- Fintech
- Loan Origination
- Banking
- Financial Services
website: https://blend.com
---
