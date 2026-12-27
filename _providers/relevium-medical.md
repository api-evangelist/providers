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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/relevium-medical/well-known/relevium-medical-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/relevium-medical-well-known.yml
- group: other
  title: ''
  type: Leadership
  url: https://www.relevium-medical.com/team
- group: other
  href: https://artifacts.apis.io/relevium-medical/hosts/relevium-medical-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/relevium-medical-hosts.yml
- group: other
  href: https://artifacts.apis.io/relevium-medical/vendors/relevium-medical-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/relevium-medical-vendors.yml
- group: auth
  href: https://artifacts.apis.io/relevium-medical/security/relevium-medical-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/relevium-medical-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://relevium-medical.com/
- group: operate
  title: ''
  type: Contact
  url: https://www.relevium-medical.com/contact-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.iubenda.com/privacy-policy/15798458
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.iubenda.com/terms-and-conditions/15798458
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/releviummedical/
coverage:
  checked: '2026-12-23'
  detail: Relevium Medical is a clinical-stage biopharmaceutical company (TRPV1 ablation therapeutics for pain and urology) whose only web presence is a Squarespace marketing site with no developer, API or docs pages in its sitemap, and api.relevium-medical.com does not resolve.
  evidence:
  - status: 200
    url: https://www.relevium-medical.com/
  - status: 200
    url: https://www.relevium-medical.com/sitemap.xml
  - status: 404
    url: https://www.relevium-medical.com/llms.txt
  reason: not-a-software-company
  state: none
created: '2026-12-23'
description: Relevium Medical Limited is a Galway, Ireland biopharmaceutical company developing injectable, TRPV1-targeting small-molecule ablation therapeutics (lead program RM-010) for chronic pain, including osteoarthritis, and urology disorders rooted in peripheral nervous system hyperexcitability. A spin-out of the BioInnovate program backed by Y Combinator. It publishes no public API, SDK or developer program; its web presence is a Squarespace marketing site.
image: http://static1.squarespace.com/static/6929a0812a65625fb1a5dd6a/t/6aad434a6f0370167996821b/1789739850823/social+sharing+%281%29.png?format=1500w
layout: provider
modified: '2026-12-23'
name: Relevium Medical
nav: Providers
network: true
overview: Relevium Medical is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biopharmaceutical, Healthcare, Pain Management, and Urology.
random_paper: 37
score:
  band: minimal
  composite: 8.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.15
      facet: regulatory
      mean: 12.1
      score: 13.1
      weight: 0.15
    base: 8.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.55
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Relevium Medical Domain Security
  slug: relevium-medical-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: relevium-medical
tags:
- Company
- Biopharmaceutical
- Healthcare
- Pain Management
- Urology
- Life Sciences
website: https://relevium-medical.com/
---
