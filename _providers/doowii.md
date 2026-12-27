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
  band: agent-aware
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 15.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Doowii API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-01); not the provider's own document.
  name: Doowii API
  slug: doowii-api
artifact_total: 5
common:
- group: design
  href: https://artifacts.apis.io/doowii/rules/doowii-rules.yml
  title: ''
  type: Spectral
  url: rules/doowii-rules.yml
- group: design
  href: https://artifacts.apis.io/doowii/json-ld/doowii-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/doowii-context.jsonld
- group: design
  href: https://artifacts.apis.io/doowii/vocabulary/doowii-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/doowii-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/doowii/data-model/doowii-data-model.yml
  title: ''
  type: DataModel
  url: data-model/doowii-data-model.yml
- group: operate
  href: https://artifacts.apis.io/doowii/changelog/doowii-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/doowii-changelog.yml
- group: design
  href: https://artifacts.apis.io/doowii/conformance/doowii-conformance.yml
  title: ''
  type: Conformance
  url: conformance/doowii-conformance.yml
- group: agent
  href: https://artifacts.apis.io/doowii/llms/doowii-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/doowii-llms.txt
- group: agent
  href: https://artifacts.apis.io/doowii/well-known/doowii-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/doowii-well-known.yml
- group: other
  href: https://artifacts.apis.io/doowii/hosts/doowii-hosts.yml
  title: ''
  type: Hosts
  url: hosts/doowii-hosts.yml
- group: other
  href: https://artifacts.apis.io/doowii/vendors/doowii-vendors.yml
  title: ''
  type: Vendors
  url: vendors/doowii-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.doowii.io/
- group: operate
  title: ''
  type: ChangeLog
  url: https://changelog.doowii.io/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://support.doowii.io/getting-started/quickstart
- group: auth
  href: https://artifacts.apis.io/doowii/security/doowii-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/doowii-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.doowii.io/
- group: operate
  title: ''
  type: Support
  url: https://support.doowii.io/
- group: company
  title: ''
  type: Blog
  url: https://www.doowii.io/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.doowii.io/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.doowii.io/privacy
coverage:
  checked: '2026-12-01'
  detail: Domain is listed for sale with no API documentation or contracts.
  evidence:
  - status: 200
    url: https://doowii.com
  reason: not-a-software-company
  state: none
created: '2026-11-30'
description: Doowii provides a unified data platform for education, integrating institutional data, analytics, and AI into a managed solution. The platform enables educators to connect, govern, and analyze data across K‑12 and higher‑education institutions, offering tools for enrollment, retention, chronic absenteeism, and AI‑driven insights. Doowii emphasizes security, compliance, and support, serving schools and districts with a cloud‑based data ecosystem.
image: https://www.doowii.io/images/og-default.png
json_schemas:
- name: GetGettingStartedQuickstartIntroducingDoowiiMdResponse
  property_count: 3
  slug: doowii-get-getting-started-quickstart-introducing-doowii-md-response
jsonld:
- class_count: 1
  name: Doowii Context
  property_count: 3
  slug: doowii-context
layout: provider
modified: '2026-11-30'
name: Doowii
nav: Providers
network: true
overview: 'Doowii is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Education, Data Platform, Analytics, Artificial Intelligence, and K-12.


  The Doowii catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Doowii''s developer surface includes changelog, getting-started guide, support, engineering blog, and 15 more developer resources.'
random_paper: 11
rules:
- authorship: generated
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: Doowii API Rules
  rule_count: 37
  severity_counts:
    error: 32
    hint: 0
    info: 1
    warn: 4
  slug: doowii-rules
score:
  band: emerging
  composite: 24.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.46
      facet: regulatory
      mean: 18.4
      score: 15.3
      weight: 0.15
    base: 24.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.34
  coverage:
    artifact_dirs: 20
    catalog_earned: 48.2
    catalog_earned_first_party: 0.0
    catalog_gap: 66.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 19.6
    developer_ergonomics: 18.6
    discoverability: 64.3
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 24.3
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 15.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Doowii Domain Security
  slug: doowii-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: doowii
tags:
- Education
- Data Platform
- Analytics
- Artificial Intelligence
- K-12
website: https://www.doowii.io/
---
