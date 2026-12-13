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
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 1.1
  scored_at: '2026-12-12'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/dentlink/llms/dentlink-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dentlink-llms.txt
- group: other
  href: https://artifacts.apis.io/dentlink/hosts/dentlink-hosts.yml
  title: ''
  type: Hosts
  url: hosts/dentlink-hosts.yml
- group: other
  href: https://artifacts.apis.io/dentlink/vendors/dentlink-vendors.yml
  title: ''
  type: Vendors
  url: vendors/dentlink-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.dentlink.io/tos
- group: operate
  title: ''
  type: Support
  url: https://www.dentlink.io/help
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.dentlink.io/privacy-policy
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.dentlink.io/
- group: company
  title: ''
  type: Blog
  url: https://www.dentlink.io/blog/
- group: auth
  href: https://artifacts.apis.io/dentlink/security/dentlink-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dentlink-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.dentlink.io
- group: commercial
  href: https://artifacts.apis.io/dentlink/terms/dentlink-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/dentlink-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/dentlink/privacy/dentlink-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/dentlink-privacy-policy.yml
- group: docs
  href: https://artifacts.apis.io/dentlink/ai-preferences/dentlink-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/dentlink-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/dentlink/data-license/dentlink-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/dentlink-data-license.yml
coverage:
  checked: '2026-10-23'
  detail: The main website loads a Cloudflare challenge and serves JavaScript‑rendered content, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://www.dentlink.io
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-22'
description: Dentlink is a dental laboratory platform offering a range of services including crowns, bridges, implants, veneers, and digital denture solutions. It provides a web portal for clinics to submit cases, access scanners compatibility, and view educational blog content, aiming to streamline dental lab workflows and improve patient outcomes.
image: https://www.dentlink.io/wp-content/uploads/2026/05/OG-img_3.png
layout: provider
modified: '2026-10-22'
name: Dentlink
nav: Providers
network: true
overview: 'Dentlink is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Dental, Lab, Platform, Services, and Dentistry.


  Dentlink''s developer surface includes support, engineering blog, and 12 more developer resources.'
random_paper: 17
score:
  band: emerging
  composite: 13.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 15.1
      score: 7.8
      weight: 0.15
    base: 14.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.67
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 13.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.8
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/dentlink/dentlink-2026-11-03T130537.png
security:
- kind: domain-security
  name: Dentlink Domain Security
  slug: dentlink-domain-security
  summary_line: TLSv1.3
slug: dentlink
tags:
- Dental
- Lab
- Platform
- Services
- Dentistry
website: https://www.dentlink.io
---
