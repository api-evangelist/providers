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
  band: agent-ready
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 35.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: VigiFlow provides case management and e‑reporting tools for pharmacovigilance, documented at the support site.
  name: VigiFlow API
  slug: vigiflow-api
- description: 'Uppsala Monitoring Centre (WHO) API as documented publicly: 15 operations. Contract generated from the documentation by API Evangelist (2026-11-09); not the provider''s own document.'
  name: Uppsala Monitoring Centre (WHO) API
  slug: who-umc-org-api
artifact_total: 4
common:
- group: other
  href: https://artifacts.apis.io/who-umc-org/capabilities/who-umc-org-capability-edges.yml
  title: Uppsala Monitoring Centre (WHO) Business Capability Map
  type: CapabilityMap
  url: capabilities/who-umc-org-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/who-umc-org/rules/who-umc-org-rules.yml
  title: ''
  type: Spectral
  url: rules/who-umc-org-rules.yml
- group: design
  href: https://artifacts.apis.io/who-umc-org/vocabulary/who-umc-org-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/who-umc-org-vocabulary.yml
- group: operate
  href: https://artifacts.apis.io/who-umc-org/changelog/who-umc-org-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/who-umc-org-changelog.yml
- group: design
  href: https://artifacts.apis.io/who-umc-org/conformance/who-umc-org-conformance.yml
  title: ''
  type: Conformance
  url: conformance/who-umc-org-conformance.yml
- group: agent
  href: https://artifacts.apis.io/who-umc-org/llms/who-umc-org-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/who-umc-org-llms.txt
- group: agent
  href: https://artifacts.apis.io/who-umc-org/well-known/who-umc-org-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/who-umc-org-well-known.yml
- group: other
  href: https://artifacts.apis.io/who-umc-org/hosts/who-umc-org-hosts.yml
  title: ''
  type: Hosts
  url: hosts/who-umc-org-hosts.yml
- group: other
  href: https://artifacts.apis.io/who-umc-org/vendors/who-umc-org-vendors.yml
  title: ''
  type: Vendors
  url: vendors/who-umc-org-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://support.who-umc.org/
- group: operate
  title: ''
  type: StatusPage
  url: https://who-umc.org/status/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://who-umc.org/about-this-website/privacy-policy/
- group: start
  title: ''
  type: Login
  url: https://who-umc.org/login/
- group: docs
  title: ''
  type: Documentation
  url: https://who-umc.org/whodrug/documentation/
- group: start
  title: ''
  type: GettingStarted
  url: https://support.who-umc.org/vigiflow/getting-started-with-vigiflow
- group: auth
  href: https://artifacts.apis.io/who-umc-org/security/who-umc-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/who-umc-org-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://who-umc.org/
coverage:
  checked: '2026-11-09'
  detail: Documentation is public but no OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found.
  evidence:
  - status: 404
    url: https://api.who-umc.org/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-09'
description: Uppsala Monitoring Centre (WHO) advances pharmacovigilance science and practice worldwide, offering data collection, case management, e‑reporting, and drug information services. It supports the World Health Organization and national authorities with tools like VigiFlow, VigiBase, WHODrug, and VigiLyze, providing standards, training, and technology to improve medicine safety.
image: https://who-umc.org/static/umc-logo-new.svg
layout: provider
modified: '2026-11-09'
name: Uppsala Monitoring Centre (WHO)
nav: Providers
network: true
overview: 'Uppsala Monitoring Centre (WHO) is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Pharmacovigilance, Health, Data Services, and WHO.


  The Uppsala Monitoring Centre (WHO) catalog on APIs.io includes 1 Spectral governance ruleset.


  Uppsala Monitoring Centre (WHO)''s developer surface includes changelog, support, documentation, getting-started guide, and 13 more developer resources.'
random_paper: 37
rules:
- authorship: generated
  effective_rule_count: 74
  extends:
  - spectral:oas
  name: Uppsala Monitoring Centre (WHO) API Rules
  rule_count: 33
  severity_counts:
    error: 28
    hint: 0
    info: 2
    warn: 3
  slug: who-umc-org-rules
score:
  band: emerging
  composite: 26.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.0
      facet: regulatory
      mean: 12.1
      score: 12.1
      weight: 0.15
    base: 26.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.34
  coverage:
    artifact_dirs: 15
    catalog_earned: 37.8
    catalog_earned_first_party: 0.0
    catalog_gap: 77.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 35.6
    contract_quality: 11.9
    developer_ergonomics: 25.6
    discoverability: 64.3
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 26.3
  provenance:
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 12.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Uppsala Monitoring Centre (WHO) Domain Security
  slug: who-umc-org-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: who-umc-org
tags:
- Company
- Pharmacovigilance
- Health
- Data Services
- WHO
website: https://who-umc.org/
---
