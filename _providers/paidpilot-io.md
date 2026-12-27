---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: full
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 27.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: PaidPilot Agentic Access
  operation_count: 6
  slug: paidpilot-io-agentic-access
  summary_line: 6 operations · 6 acting
api_count: 1
apis:
- baseURL: https://api.paidpilot.io
  baseurl_source: declared
  description: The Invoice From Timesheet API from PaidPilot — 1 operation(s) for invoice from timesheet.
  name: PaidPilot Invoice From Timesheet API
  slug: paidpilot-io-invoice-from-timesheet-api
- baseURL: https://api.paidpilot.io
  baseurl_source: declared
  description: The Invoice.pdf API from PaidPilot — 1 operation(s) for invoice.pdf.
  name: PaidPilot Invoice.pdf API
  slug: paidpilot-io-invoice-pdf-api
- baseURL: https://api.paidpilot.io
  baseurl_source: declared
  description: The Late Fee API from PaidPilot — 1 operation(s) for late fee.
  name: PaidPilot Late Fee API
  slug: paidpilot-io-late-fee-api
- baseURL: https://api.paidpilot.io
  baseurl_source: declared
  description: The Payment Terms API from PaidPilot — 1 operation(s) for payment terms.
  name: PaidPilot Payment Terms API
  slug: paidpilot-io-payment-terms-api
- baseURL: https://api.paidpilot.io
  baseurl_source: declared
  description: The Receivables Report API from PaidPilot — 1 operation(s) for receivables report.
  name: PaidPilot Receivables Report API
  slug: paidpilot-io-receivables-report-api
- baseURL: https://api.paidpilot.io
  baseurl_source: declared
  description: The Reminder Draft API from PaidPilot — 1 operation(s) for reminder draft.
  name: PaidPilot Reminder Draft API
  slug: paidpilot-io-reminder-draft-api
artifact_total: 10
common:
- group: other
  href: https://artifacts.apis.io/paidpilot-io/capabilities/paidpilot-io-capability-edges.yml
  title: PaidPilot Business Capability Map
  type: CapabilityMap
  url: capabilities/paidpilot-io-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/paidpilot-io/agentic-access/paidpilot-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/paidpilot-io-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/paidpilot-io/rules/paidpilot-io-rules.yml
  title: ''
  type: Spectral
  url: rules/paidpilot-io-rules.yml
- group: agent
  href: https://artifacts.apis.io/paidpilot-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/paidpilot-io/errors/paidpilot-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/paidpilot-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/paidpilot-io/conformance/paidpilot-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/paidpilot-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/paidpilot-io/llms/paidpilot-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/paidpilot-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/paidpilot-io/well-known/paidpilot-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/paidpilot-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/paidpilot-io/hosts/paidpilot-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/paidpilot-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/paidpilot-io/vendors/paidpilot-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/paidpilot-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/paidpilot-io/security/paidpilot-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/paidpilot-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://paidpilot.io/
- group: docs
  title: ''
  type: APIReference
  url: https://api.paidpilot.io/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://paidpilot.io/generator.html
- group: operate
  title: ''
  type: Support
  url: https://paidpilot.io/faq.html
- group: company
  title: ''
  type: Blog
  url: https://paidpilot.io/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://paidpilot.io/privacy.html
created: '2026-11-20'
description: PaidPilot provides a free, no‑signup invoice generator and a suite of invoice‑related tools that run entirely in the browser. Users can create professional PDFs, payment reminders, late‑fee calculators, and other financial documents instantly. The service is built and maintained by DME Computer Services and operates without storing user data, emphasizing privacy and ease of use. It also offers an API for agents to generate invoices programmatically, with pay‑per‑call pricing in USDC.
image: https://paidpilot.io/og.png
layout: provider
modified: '2026-11-20'
name: PaidPilot
nav: Providers
network: true
overview: 'PaidPilot publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Invoice From Timesheet API, Invoice.pdf API, Late Fee API, and 3 more. Tagged areas include Finance, Invoicing, No Sign Up, and Privacy.


  The PaidPilot catalog on APIs.io includes 1 Spectral governance ruleset.


  PaidPilot''s developer surface includes API reference, getting-started guide, support, engineering blog, and 13 more developer resources.'
random_paper: 27
rules:
- authorship: generated
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: PaidPilot API Rules
  rule_count: 37
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 1
  slug: paidpilot-io-rules
score:
  band: thin
  composite: 29.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.85
      facet: regulatory
      mean: 15.1
      score: 9.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 30.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.28
  coverage:
    artifact_dirs: 17
    catalog_earned: 36.5
    catalog_earned_first_party: 0.0
    catalog_gap: 78.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 18.2
    contract_quality: 56.0
    developer_ergonomics: 27.3
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 29.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: PaidPilot Domain Security
  slug: paidpilot-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: invoicing
  slug: paidpilot-io-invoicing
  url: https://artifacts.apis.io/paidpilot-io/skills/paidpilot-io-invoicing.md
slug: paidpilot-io
tags:
- Finance
- Invoicing
- No Sign Up
- Privacy
website: https://paidpilot.io/
---
