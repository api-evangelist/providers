---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
- group: design
  href: https://artifacts.apis.io/perspectives-health/conformance/perspectives-health-conformance.yml
  title: ''
  type: Conformance
  url: conformance/perspectives-health-conformance.yml
- group: other
  href: https://artifacts.apis.io/perspectives-health/hosts/perspectives-health-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/perspectives-health-hosts.yml
- group: other
  href: https://artifacts.apis.io/perspectives-health/vendors/perspectives-health-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/perspectives-health-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.perspectiveshealth.ai/news/corey-jentry.html
- group: auth
  href: https://artifacts.apis.io/perspectives-health/security/perspectives-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/perspectives-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://perspectiveshealth.ai/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.perspectiveshealth.ai/privacy.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.perspectiveshealth.ai/terms.html
- group: start
  title: ''
  type: Login
  url: https://app.perspectiveshealth.ai/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Perspectives-Health
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.perspectiveshealth.ai/privacy.html
coverage:
  checked: '2026-12-23'
  detail: Perspectives Health's site is a marketing page for its behavioral-health audit and scribe platform with demo-booking links only; app.perspectiveshealth.ai is a customer sign-in portal, the GitHub org has no public repositories, and no API, docs host, llms.txt or contract was found on any of its hosts.
  evidence:
  - status: 200
    url: https://www.perspectiveshealth.ai/
  - status: 200
    url: https://app.perspectiveshealth.ai/
  - status: 404
    url: https://perspectiveshealth.ai/llms.txt
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Perspectives Health, Inc. (branded Perspectives) is a Y Combinator Summer 2025 company building AI software for behavioral health programs. Its platform runs nightly audits that review every chart and email clinicians what to fix, generates utilization review (UR) packets from the chart, provides an AI scribe that writes notes and assessments, and builds audit-defense evidence for payer and auditor reviews. It states HIPAA compliance and publishes a Business Associate Agreement. No public API, developer documentation or machine-readable contract is published; customers use a sign-in web portal.
image: https://www.perspectiveshealth.ai/assets/og-image.png
layout: provider
modified: '2026-12-23'
name: Perspectives Health
nav: Providers
network: true
overview: Perspectives Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Behavioral Health, Artificial Intelligence, and Clinical Documentation.
plans:
- name: Perspectives Health Plans Pricing
  plan_count: 0
  slug: perspectives-health-plans-pricing
random_paper: 24
score:
  band: emerging
  composite: 13.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.5
      facet: regulatory
      mean: 12.1
      score: 15.4
      weight: 0.15
    base: 13.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.84
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 4.8
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 15.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Perspectives Health Domain Security
  slug: perspectives-health-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: perspectives-health
tags:
- Company
- Healthcare
- Behavioral Health
- Artificial Intelligence
- Clinical Documentation
- Revenue Cycle Management
- HIPAA
website: https://perspectiveshealth.ai/
---
