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
  url: https://trust.getpeppermint.ai/
- group: auth
  href: https://artifacts.apis.io/peppermint/security/peppermint-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/peppermint-trust-center.yml
- group: other
  href: https://artifacts.apis.io/peppermint/hosts/peppermint-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/peppermint-hosts.yml
- group: build
  href: https://artifacts.apis.io/peppermint/integrations/peppermint-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/peppermint-integration-edges.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.getpeppermint.ai/
- group: auth
  href: https://artifacts.apis.io/peppermint/security/peppermint-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/peppermint-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.getpeppermint.ai
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.getpeppermint.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.getpeppermint.ai/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://trust.getpeppermint.ai/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.getpeppermint.ai/privacy
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://api.getpeppermint.ai/graphql
  - status: 200
    url: https://www.getpeppermint.ai
  reason: partner-login
  state: gated
created: '2026-12-23'
description: Peppermint (Peppermint, Inc., San Francisco) is an AI-powered financial operations platform built exclusively for clinical research sites and hospital systems. It combines expert billers with automation that reads clinical trial agreements, captures visits and procedures at the source, validates them against what was invoiced and paid, and reconciles sponsor and CRO payments, working inside the CTMS, payment portals, Gmail and bank accounts a site already runs. Seed funding led by Moxxie with participation from Homebrew. It publishes no public developer API; its web app and private backend are customer-only.
image: https://www.getpeppermint.ai/img/_512x512_crop_center-center_none/peppermint-favicon.png
layout: provider
modified: '2026-12-23'
name: Peppermint
nav: Providers
network: true
overview: Peppermint is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Clinical Trials, Clinical Research, Healthcare, and Financial Operations.
random_paper: 12
score:
  band: emerging
  composite: 11.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.66
      facet: regulatory
      mean: 12.1
      score: 16.5
      weight: 0.15
    base: 10.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.44
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 16.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Peppermint Domain Security
  slug: peppermint-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: Peppermint Trust Center
  slug: peppermint-trust-center
  summary_line: SOC 2 Type 1
slug: peppermint
tags:
- Company
- Clinical Trials
- Clinical Research
- Healthcare
- Financial Operations
- Revenue Cycle Management
- Billing
- Reconciliation
- Artificial Intelligence
website: https://www.getpeppermint.ai
---
