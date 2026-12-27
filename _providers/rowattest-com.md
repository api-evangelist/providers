---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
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
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: RowAttest Agentic Access
  operation_count: 9
  slug: rowattest-com-agentic-access
  summary_line: 9 operations · 2 acting
api_count: 1
apis:
- baseURL: https://app.rowattest.com
  baseurl_source: declared
  description: The Attestations API from RowAttest — 1 operation(s) for attestations.
  name: RowAttest Attestations API
  slug: rowattest-com-attestations-api
- baseURL: https://app.rowattest.com
  baseurl_source: declared
  description: The Projects API from RowAttest — 2 operation(s) for projects.
  name: RowAttest Projects API
  slug: rowattest-com-projects-api
- baseURL: https://app.rowattest.com
  baseurl_source: declared
  description: The Runs API from RowAttest — 4 operation(s) for runs.
  name: RowAttest Runs API
  slug: rowattest-com-runs-api
- baseURL: https://app.rowattest.com
  baseurl_source: declared
  description: The Verify API from RowAttest — 1 operation(s) for verify.
  name: RowAttest Verify API
  slug: rowattest-com-verify-api
artifact_total: 16
common:
- group: other
  href: https://artifacts.apis.io/rowattest-com/capabilities/rowattest-com-capability-edges.yml
  title: RowAttest Business Capability Map
  type: CapabilityMap
  url: capabilities/rowattest-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/rowattest-com/agentic-access/rowattest-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/rowattest-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/rowattest-com/plans/rowattest-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rowattest-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/rowattest-com/rules/rowattest-com-rules.yml
  title: ''
  type: Spectral
  url: rules/rowattest-com-rules.yml
- group: design
  href: https://artifacts.apis.io/rowattest-com/json-ld/rowattest-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/rowattest-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/rowattest-com/vocabulary/rowattest-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/rowattest-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/rowattest-com/data-model/rowattest-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/rowattest-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/rowattest-com/conventions/rowattest-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/rowattest-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/rowattest-com/conventions/rowattest-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/rowattest-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/rowattest-com/errors/rowattest-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/rowattest-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/rowattest-com/conformance/rowattest-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rowattest-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/rowattest-com/hosts/rowattest-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/rowattest-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/rowattest-com/vendors/rowattest-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/rowattest-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://app.rowattest.com/login
- group: auth
  href: https://artifacts.apis.io/rowattest-com/authentication/rowattest-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/rowattest-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/rowattest-com/security/rowattest-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rowattest-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rowattest.com/
- group: docs
  title: ''
  type: Documentation
  url: https://rowattest.com/mcp
- group: docs
  title: ''
  type: APIReference
  url: https://app.rowattest.com/api/v1/openapi.json
- group: commercial
  title: ''
  type: Pricing
  url: https://rowattest.com/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/rowattest
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://rowattest.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://rowattest.com/terms.html
created: '2026-11-23'
description: RowAttest provides automated testing of Supabase Row-Level Security (RLS) policies. It runs simulated attacks against Supabase projects to detect data exposure risks, generates signed attestation reports, and offers a free tier for limited scans. The service helps developers ensure their Supabase applications enforce proper access controls and protect tenant data.
image: https://rowattest.com/assets/og-v2.png
json_schemas:
- name: Attestation
  property_count: 9
  slug: rowattest-com-attestation
- name: Findings
  property_count: 16
  slug: rowattest-com-findings
- name: Fingerprint
  property_count: 3
  slug: rowattest-com-fingerprint
- name: Project
  property_count: 8
  slug: rowattest-com-project
- name: Run
  property_count: 11
  slug: rowattest-com-run
- name: Verification
  property_count: 6
  slug: rowattest-com-verification
jsonld:
- class_count: 9
  name: Rowattest Com Context
  property_count: 44
  slug: rowattest-com-context
layout: provider
modified: '2026-11-23'
name: RowAttest
nav: Providers
network: true
overview: 'RowAttest publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Attestations API, Projects API, Runs API, and 1 more. Tagged areas include Security, Supabase, RLS, Data Protection, and Software-as-a-Service.


  The RowAttest catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  RowAttest''s developer surface includes authentication, documentation, API reference, pricing, and 19 more developer resources.'
plans:
- name: RowAttest Plans Pricing
  plan_count: 2
  slug: rowattest-com-plans-pricing
random_paper: 9
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: RowAttest API Rules
  rule_count: 47
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 1
  slug: rowattest-com-rules
score:
  band: developing
  composite: 43.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.46
  coverage:
    artifact_dirs: 22
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 68.8
    developer_ergonomics: 27.9
    discoverability: 66.1
    operational_transparency: 4.8
  previous_composite: 43.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: RowAttest Authentication
  slug: rowattest-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: RowAttest Domain Security
  slug: rowattest-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: rowattest-com
tags:
- Security
- Supabase
- RLS
- Data Protection
- Software-as-a-Service
website: https://rowattest.com/
---
