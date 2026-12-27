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
api_count: 0
artifact_total: 2
common:
- group: auth
  title: ''
  type: Compliance
  url: https://trust.vitalize.care/
- group: auth
  href: https://artifacts.apis.io/vitalize/security/vitalize-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/vitalize-trust-center.yml
- group: other
  href: https://artifacts.apis.io/vitalize/hosts/vitalize-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/vitalize-hosts.yml
- group: other
  href: https://artifacts.apis.io/vitalize/vendors/vitalize-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/vitalize-vendors.yml
- group: auth
  href: https://artifacts.apis.io/vitalize/security/vitalize-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vitalize-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vitalize.care
- group: company
  title: ''
  type: Blog
  url: https://vitalize.care/blog
- group: start
  title: ''
  type: Login
  url: https://app.vitalize.care/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.vitalize.care/
- group: operate
  title: ''
  type: Support
  url: https://help.vitalize.care/
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.vitalize.care/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vitalize.care/legal/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://vitalize.care/legal/terms-of-use
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/vitalizecare
- group: operate
  title: ''
  type: Contact
  url: https://vitalize.care/contact
coverage:
  checked: '2026-12-24'
  detail: Vitalize publishes only a Framer marketing site, a login-only web app (app.vitalize.care, with dev.vitalize.care as its dev environment), a Pylon help center that redirects to the app login, a status page and a Vanta trust center; no API reference, developer docs, OpenAPI, llms.txt or MCP surface exists on any of its hosts.
  evidence:
  - status: 200
    url: https://vitalize.care
  - status: 200
    url: https://dev.vitalize.care/
  - status: 200
    url: https://help.vitalize.care/
  - status: 404
    url: https://vitalize.care/llms.txt
  - status: 403
    url: https://vitalize.care/mcp
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: Vitalize (Vitalize Care, Inc., San Francisco) builds an AI platform for health systems that unifies nurse and clinical staffing, scheduling, patient flow and capacity management, with AI-powered scheduling, a command center for staffing offices, flow and capacity optimization and predictive analytics. It is backed by Y Combinator and Oak HC/FT. Vitalize sells a customer-facing web application and does not publish a public developer program, API reference or machine-readable contract.
image: https://framerusercontent.com/images/IdzcP6sPvZMdPIX3FeD8N8FR2Tw.png
layout: provider
modified: '2026-12-24'
name: Vitalize
nav: Providers
network: true
overview: 'Vitalize is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Workforce Management, Scheduling, and Artificial Intelligence.


  Vitalize''s developer surface includes engineering blog, support, and 13 more developer resources.'
random_paper: 32
score:
  band: emerging
  composite: 16.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.06
      facet: regulatory
      mean: 12.1
      score: 12.5
      weight: 0.15
    base: 16.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.83
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 19.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 12.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Vitalize Domain Security
  slug: vitalize-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Vitalize Trust Center
  slug: vitalize-trust-center
  summary_line: SOC 2 Type II
slug: vitalize
tags:
- Company
- Healthcare
- Workforce Management
- Scheduling
- Artificial Intelligence
- Hospitals
website: https://vitalize.care
---
