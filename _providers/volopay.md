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
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/volopay/plans/volopay-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/volopay-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/volopay/llms/volopay-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/volopay-llms.txt
- group: auth
  href: https://artifacts.apis.io/volopay/well-known/volopay-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/volopay-help-security.txt
- group: agent
  href: https://artifacts.apis.io/volopay/well-known/volopay-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/volopay-well-known.yml
- group: other
  href: https://artifacts.apis.io/volopay/hosts/volopay-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/volopay-hosts.yml
- group: build
  href: https://artifacts.apis.io/volopay/integrations/volopay-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/volopay-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/volopay/vendors/volopay-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/volopay-vendors.yml
- group: auth
  href: https://artifacts.apis.io/volopay/security/volopay-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/volopay-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.volopay.com/
- group: company
  title: ''
  type: Blog
  url: https://www.volopay.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.volopay.com/pricing/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.volopay.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.volopay.com/terms/
- group: operate
  title: ''
  type: Support
  url: https://help.volopay.co/en/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/volopay
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/volopay/
- group: build
  title: ''
  type: Integrations
  url: https://www.volopay.com/integration/
coverage:
  checked: '2026-12-24'
  detail: Volopay's site, llms.txt (83 pages indexed), sitemap and Intercom help center (help.volopay.co) document only the spend-management product and native accounting integrations; no API reference, developer portal or spec exists, and the developers/docs/api subdomains are a wildcard serving the same 1.3 KB app SPA shell.
  evidence:
  - status: 200
    url: https://www.volopay.com/llms.txt
  - status: 200
    url: https://help.volopay.co/en/collections/9878831-integrations
  - status: 200
    url: https://developers.volopay.com/
  - status: 404
    url: https://www.volopay.com/api/
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: Volopay provides a spend management platform that combines corporate card issuance, accounts payable, procurement, expense management and multi‑currency business accounts for finance teams of companies. The platform lets teams approve spending, pay suppliers, collect receivables and reconcile cash in one automated system. Customers include startups, hotel groups, agencies and field‑service firms.
image: https://www.volopay.com/pictures/share-card.png
layout: provider
modified: '2026-12-24'
name: Volopay
nav: Providers
network: true
overview: 'Volopay is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Spend Management, Corporate Cards, Accounts Payable, Procurement, and Expense Management.


  Volopay''s developer surface includes engineering blog, pricing, support, and 14 more developer resources.'
plans:
- name: Volopay Plans Pricing
  plan_count: 5
  slug: volopay-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 0
  name: Volopay Rate Limits
  slug: volopay-rate-limits
score:
  band: emerging
  composite: 19.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.54
      facet: regulatory
      mean: 19.5
      score: 15.9
      weight: 0.15
    base: 20.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.55
  coverage:
    artifact_dirs: 9
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 66.1
    operational_transparency: 14.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 15.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Volopay Domain Security
  slug: volopay-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: volopay
tags:
- Spend Management
- Corporate Cards
- Accounts Payable
- Procurement
- Expense Management
- Business Accounts
website: https://www.volopay.com/
---
