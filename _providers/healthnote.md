---
access_model:
  confidence: low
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
- group: commercial
  href: https://artifacts.apis.io/healthnote/plans/healthnote-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/healthnote-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/healthnote/changelog/healthnote-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/healthnote-changelog.yml
- group: agent
  href: https://artifacts.apis.io/healthnote/llms/healthnote-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/healthnote-llms.txt
- group: auth
  href: https://artifacts.apis.io/healthnote/well-known/healthnote-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/healthnote-help-security.txt
- group: agent
  href: https://artifacts.apis.io/healthnote/well-known/healthnote-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/healthnote-well-known.yml
- group: other
  href: https://artifacts.apis.io/healthnote/hosts/healthnote-hosts.yml
  title: ''
  type: Hosts
  url: hosts/healthnote-hosts.yml
- group: other
  href: https://artifacts.apis.io/healthnote/vendors/healthnote-vendors.yml
  title: ''
  type: Vendors
  url: vendors/healthnote-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.healthnote.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://healthnote.com/legal/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://help.healthnote.com/en/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://healthnote.com/legal/privacy-policy
- group: start
  title: ''
  type: GettingStarted
  url: https://help.healthnote.com/en/articles/9888906-getting-started-with-health-note-scribe
- group: docs
  title: ''
  type: Documentation
  url: https://help.healthnote.com/
- group: auth
  href: https://artifacts.apis.io/healthnote/security/healthnote-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/healthnote-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://healthnote.com
coverage:
  checked: '2026-12-03'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL contracts were found despite public documentation pages.
  evidence:
  - status: 200
    url: https://help.healthnote.com/en/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-03'
description: HealthNote provides an AI‑driven platform that automates patient intake, appointment scheduling, and clinical documentation for health systems, urgent‑care centers, and specialty practices. Founded by a practicing physician, the company aims to streamline the pre‑visit workflow, reduce clinician paperwork, and improve patient experience through intelligent voice and chat agents. The solution integrates with major EHRs such as Epic and Athena, offering configurable workflows that can cut documentation time by up to 80% and generate measurable ROI for providers.
image: https://cdn.prod.website-files.com/68f272f770621d6d4e459424/69128c4d9c3d627c4d3ce713_1a2ca4cbd07d7d1454558a1f1e5bc6c1_OpenGraph.png
layout: provider
modified: '2026-12-03'
name: Healthnote
nav: Providers
network: true
overview: 'Healthnote is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Artificial Intelligence, Automation, and Patient Intake.


  Healthnote''s developer surface includes changelog, support, getting-started guide, documentation, and 11 more developer resources.'
plans:
- name: Healthnote Plans Pricing
  plan_count: 2
  slug: healthnote-plans-pricing
random_paper: 28
score:
  band: emerging
  composite: 23.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.57
      facet: regulatory
      mean: 12.1
      score: 15.9
      weight: 0.15
    base: 22.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.47
  coverage:
    artifact_dirs: 11
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 66.1
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 15.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/healthnote/healthnote-2026-12-08T214051.png
security:
- kind: domain-security
  name: Healthnote Domain Security
  slug: healthnote-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: healthnote
tags:
- Company
- Healthcare
- Artificial Intelligence
- Automation
- Patient Intake
- EHR Integration
website: https://healthnote.com
---
