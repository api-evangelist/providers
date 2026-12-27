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
  url: https://security.safebeat.com/
- group: auth
  href: https://artifacts.apis.io/safebeat/security/safebeat-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/safebeat-trust-center.yml
- group: other
  href: https://artifacts.apis.io/safebeat/hosts/safebeat-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/safebeat-hosts.yml
- group: other
  title: ''
  type: Leadership
  url: https://safebeat.com/team/dryden/
- group: auth
  href: https://artifacts.apis.io/safebeat/security/safebeat-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/safebeat-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://safebeat.com
- group: company
  title: ''
  type: Blog
  url: https://safebeat.com/blog/
- group: company
  title: ''
  type: Newsroom
  url: https://safebeat.com/news/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://safebeat.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://safebeat.com/terms-of-use/
- group: operate
  title: ''
  type: Support
  url: https://safebeat.com/contact/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://safebeat.com/privacy-policy/
coverage:
  checked: '2026-12-23'
  detail: SafeBeat Rx's WordPress site describes an investigational, not-for-sale cardiac monitoring app and links no developer docs or API reference, api.safebeat.com does not resolve, and the GitHub org it links (github.com/safebeatrx) returns 404; only a Oneleet trust center (SOC 2 Type 2, HIPAA) is public.
  evidence:
  - status: 200
    url: https://safebeat.com
  - status: 404
    url: https://safebeat.com/llms.txt
  - status: 404
    url: https://github.com/safebeatrx
  - status: 200
    url: https://security.safebeat.com/
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: SafeBeat Rx is a Y Combinator-backed digital health company building AI-based ECG analysis and a mobile-first software platform for remote therapeutic monitoring of cardiac patients, working with third-party FDA-cleared devices (mobile ECG, mobile cardiac telemetry and implantable cardiac monitors). Its product is described on its site as under development and limited to investigational use; it publishes a SOC 2 Type 2 and HIPAA trust center but no public developer API.
image: https://safebeat.com/wp-content/uploads/2022/09/logo.png
layout: provider
modified: '2026-12-23'
name: SafeBeat Rx
nav: Providers
network: true
overview: 'SafeBeat Rx is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Digital Health, Cardiology, and Remote Patient Monitoring.


  SafeBeat Rx''s developer surface includes engineering blog, support, and 10 more developer resources.'
random_paper: 27
score:
  band: emerging
  composite: 12.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.24
      facet: regulatory
      mean: 12.1
      score: 13.7
      weight: 0.15
    base: 12.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.78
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
    developer_ergonomics: 7.0
    discoverability: 51.8
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 13.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SafeBeat Rx Domain Security
  slug: safebeat-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: trust-center
  name: SafeBeat Rx Trust Center
  slug: safebeat-trust-center
  summary_line: SOC 2 Type 2, HIPAA
slug: safebeat
tags:
- Company
- Healthcare
- Digital Health
- Cardiology
- Remote Patient Monitoring
- Artificial Intelligence
website: https://safebeat.com
---
