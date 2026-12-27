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
    consent_identity: signal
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
  score: 3.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/alder/llms/alder-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/alder-llms.txt
- group: other
  href: https://artifacts.apis.io/alder/hosts/alder-hosts.yml
  title: ''
  type: Hosts
  url: hosts/alder-hosts.yml
- group: build
  href: https://artifacts.apis.io/alder/integrations/alder-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/alder-integration-edges.yml
- group: auth
  href: https://artifacts.apis.io/alder/security/alder-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/alder-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://meetalder.com/
- group: docs
  title: ''
  type: Documentation
  url: https://meetalder.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://meetalder.com/docs/getting-started/setup
- group: agent
  title: ''
  type: LLMsTxt
  url: https://meetalder.com/docs/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://meetalder.com/blog
- group: auth
  title: ''
  type: Security
  url: https://meetalder.com/security
- group: commercial
  title: ''
  type: TermsOfService
  url: https://meetalder.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://meetalder.com/privacy
- group: start
  title: ''
  type: Demo
  url: https://meetalder.com/demo
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/alderhq/
- group: other
  title: ''
  type: X
  url: https://x.com/meetalder
created: '2026-12-09'
description: Alder (meetalder.com, Y Combinator-backed) builds an AI employee for order-to-cash and accounts receivable. It submits and fixes invoices in customer AP portals such as Coupa, Ariba, OpenInvoice and custom supplier portals, chases payment with AP teams by email and phone, tracks payment promises against the bank feed, and logs every action in the ERP (NetSuite, QuickBooks, Sage Intacct, SAP, Dynamics 365 and others), with human approvals, shadow mode and undo controls.
image: https://meetalder.com/brand/alder-logo-evergreen.svg
layout: provider
modified: '2026-12-09'
name: Alder
nav: Providers
network: true
overview: 'Alder is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Accounts Receivable, Order-to-Cash, Artificial Intelligence, and Invoicing.


  Alder''s developer surface includes documentation, getting-started guide, engineering blog, and 12 more developer resources.'
plans:
- name: Alder Plans Pricing
  plan_count: 0
  slug: alder-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 0
  name: Alder Rate Limits
  slug: alder-rate-limits
score:
  band: emerging
  composite: 13.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.9
      facet: regulatory
      mean: 19.5
      score: 13.5
      weight: 0.15
    base: 14.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.94
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 55.4
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 13.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Alder Domain Security
  slug: alder-domain-security
  summary_line: TLSv1.3 · DMARC
slug: alder
tags:
- Company
- Accounts Receivable
- Order-to-Cash
- Artificial Intelligence
- Invoicing
- Payments
- Finance Automation
- ERP Integration
website: https://meetalder.com/
---
