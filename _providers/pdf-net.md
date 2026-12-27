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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 1.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: PDF Net provides PDF editing and processing APIs as described on their website.
  name: PDF Net API
  slug: pdf-net-api
artifact_total: 2
common:
- group: design
  href: https://artifacts.apis.io/pdf-net/conformance/pdf-net-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pdf-net-conformance.yml
- group: agent
  href: https://artifacts.apis.io/pdf-net/llms/pdf-net-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pdf-net-llms.txt
- group: other
  href: https://artifacts.apis.io/pdf-net/hosts/pdf-net-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pdf-net-hosts.yml
- group: other
  href: https://artifacts.apis.io/pdf-net/vendors/pdf-net-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pdf-net-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.pdf.net/
- group: operate
  title: ''
  type: ChangeLog
  url: https://pdf.net/release-notes
- group: company
  title: ''
  type: Blog
  url: https://pdf.net/blog
- group: docs
  title: ''
  type: Documentation
  url: https://help.pdf.net/
- group: auth
  href: https://artifacts.apis.io/pdf-net/security/pdf-net-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pdf-net-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pdf.net/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pdf.net/policies/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pdf.net/policies/privacy
- group: auth
  title: ''
  type: Security
  url: https://pdf.net/policies/security
- group: operate
  title: ''
  type: StatusPage
  url: https://status.pdf.net/
- group: operate
  title: ''
  type: Contact
  url: https://pdf.net/contact
coverage:
  checked: '2026-11-20'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found on any discovered host.
  evidence:
  - status: 0
    url: https://api.pdf.net/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-20'
description: pdf.net provides an online all‑in‑one PDF editor with tools for editing text, merging, splitting, signing, annotating, compressing, converting between formats, and AI‑assisted workflows. Founded in 2024, it serves over 4.3 million registered users across 180 countries, processing more than 12.5 million documents. The platform emphasizes security with AES‑256 encryption at rest and TLS in transit, and offers a web‑based interface accessible on desktop and mobile devices.
image: https://pdf.net/og/landings/home.png
layout: provider
modified: '2026-11-20'
name: pdf.net
nav: Providers
network: true
overview: 'pdf.net is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, PDF, Editing, Conversion, and Security.


  pdf.net''s developer surface includes changelog, engineering blog, documentation, and 12 more developer resources.'
random_paper: 6
score:
  band: emerging
  composite: 21.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.58
      facet: regulatory
      mean: 15.1
      score: 25.6
      weight: 0.15
    base: 19.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.22
  coverage:
    artifact_dirs: 11
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 64.3
    operational_transparency: 31.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.2
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: pdf.net Domain Security
  slug: pdf-net-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: pdf-net
tags:
- Company
- PDF
- Editing
- Conversion
- Security
- Cloud
website: https://pdf.net/
---
