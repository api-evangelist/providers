---
access_model:
  confidence: low
  label: Paid (free trial)
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: true
  try_now: false
agent_readiness:
  band: agent-aware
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/bondapp-io/plans/bondapp-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bondapp-io-plans-pricing.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.bondapp.io/security/
- group: agent
  href: https://artifacts.apis.io/bondapp-io/llms/bondapp-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bondapp-io-llms.txt
- group: auth
  href: https://artifacts.apis.io/bondapp-io/well-known/bondapp-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/bondapp-io-security.txt
- group: agent
  href: https://artifacts.apis.io/bondapp-io/well-known/bondapp-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bondapp-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/bondapp-io/hosts/bondapp-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bondapp-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/bondapp-io/vendors/bondapp-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bondapp-io-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.bondapp.io/terms-of-service/
- group: operate
  title: ''
  type: Support
  url: https://www.bondapp.io/support/
- group: auth
  title: ''
  type: Security
  url: https://www.bondapp.io/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bondapp.io/privacy-policy/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.bondapp.io/pricing/
- group: company
  title: ''
  type: Blog
  url: https://www.bondapp.io/blog/
- group: auth
  href: https://artifacts.apis.io/bondapp-io/security/bondapp-io-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/bondapp-io-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/bondapp-io/security/bondapp-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/bondapp-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/bondapp-io/security/bondapp-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bondapp-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.bondapp.io/
coverage:
  checked: '2026-12-13'
  detail: No machine‑readable API contract was found; attempts to fetch OpenAPI and GraphQL specs returned errors.
  evidence:
  - status: 400
    url: https://compliance.bondapp.io/graphql
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-11'
description: Bond is an AI-powered personal assistant that reads your email, Slack, and calendar to automatically generate and manage your to‑do list. It helps you remember tasks, delegate work, and create routines, offering a self‑updating, intelligent task management experience for individuals and teams.
image: https://www.bondapp.io/opengraph-image.png?opengraph-image.230thxvcss5u0.png
layout: provider
modified: '2026-12-11'
name: Bond
nav: Providers
network: true
overview: 'Bond is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Integration, and Enterprise Security.


  Bond''s developer surface includes support, pricing, engineering blog, and 14 more developer resources.'
plans:
- name: Bond Plans Pricing
  plan_count: 4
  slug: bondapp-io-plans-pricing
random_paper: 1
score:
  band: emerging
  composite: 23.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.52
      facet: regulatory
      mean: 15.1
      score: 31.9
      weight: 0.15
    base: 21.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.63
  coverage:
    artifact_dirs: 8
    catalog_earned: 34.0
    catalog_earned_first_party: 12.0
    catalog_gap: 81.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 57.1
    operational_transparency: 9.5
  previous_composite: 23.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Bond Domain Security
  slug: bondapp-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Bond Vulnerability Disclosure
  slug: bondapp-io-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Bond Trust Center
  slug: bondapp-io-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
slug: bondapp-io
tags:
- Artificial Intelligence
- Integration
- Enterprise Security
website: https://www.bondapp.io/
---
