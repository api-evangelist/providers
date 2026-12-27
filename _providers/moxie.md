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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/moxie/llms/moxie-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/moxie-llms.txt
- group: auth
  href: https://artifacts.apis.io/moxie/well-known/moxie-support-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/moxie-support-security.txt
- group: auth
  href: https://artifacts.apis.io/moxie/well-known/moxie-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/moxie-app-security.txt
- group: auth
  href: https://artifacts.apis.io/moxie/well-known/moxie-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/moxie-api-security.txt
- group: agent
  href: https://artifacts.apis.io/moxie/well-known/moxie-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/moxie-well-known.yml
- group: other
  href: https://artifacts.apis.io/moxie/hosts/moxie-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/moxie-hosts.yml
- group: other
  href: https://artifacts.apis.io/moxie/vendors/moxie-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/moxie-vendors.yml
- group: auth
  href: https://artifacts.apis.io/moxie/security/moxie-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/moxie-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/moxie/security/moxie-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/moxie-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.joinmoxie.com/
- group: company
  title: ''
  type: Blog
  url: https://www.joinmoxie.com/blog
- group: start
  title: ''
  type: Login
  url: https://app.joinmoxie.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.joinmoxie.com/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://support.joinmoxie.com/en/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.joinmoxie.com/terms-of-use
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.joinmoxie.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/joinmoxie
created: '2026-12-22'
description: Moxie provides a clinical‑grade operating system for medspas, delivering software, compliance tools, and expert coaching in a unified platform. The solution helps practice owners streamline operations, manage treatment plans, integrate AI features, and ensure regulatory compliance, aiming to improve patient experiences and business efficiency across the aesthetic industry.
image: https://cdn.prod.website-files.com/62d6530a61ad7106276fd746/6b253ba3e0ef916182e1768a_moxie-open-graph.jpg
layout: provider
modified: '2026-12-24'
name: Moxie
nav: Providers
network: true
overview: 'Moxie is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Med Spa, Healthcare, Software, Compliance, and Artificial Intelligence.


  Moxie''s developer surface includes engineering blog, support, and 15 more developer resources.'
random_paper: 26
score:
  band: emerging
  composite: 18.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.46
      facet: regulatory
      mean: 12.1
      score: 21.8
      weight: 0.15
    base: 16.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.12
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 66.1
    operational_transparency: 14.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 21.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Moxie Domain Security
  slug: moxie-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Moxie Trust Center
  slug: moxie-trust-center
  summary_line: trust center published
slug: moxie
tags:
- Med Spa
- Healthcare
- Software
- Compliance
- Artificial Intelligence
website: https://www.joinmoxie.com/
---
