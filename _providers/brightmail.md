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
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/brightmail/hosts/brightmail-hosts.yml
  title: ''
  type: Hosts
  url: hosts/brightmail-hosts.yml
- group: other
  href: https://artifacts.apis.io/brightmail/vendors/brightmail-vendors.yml
  title: ''
  type: Vendors
  url: vendors/brightmail-vendors.yml
- group: auth
  href: https://artifacts.apis.io/brightmail/security/brightmail-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/brightmail-domain-security.yml
- group: other
  title: Symantec
  type: ParentCompany
  url: https://apis.io/providers/symantec/
- group: company
  title: ''
  type: Website
  url: http://www.brightmail.com
coverage:
  checked: '2026-11-25'
  detail: Brightmail was absorbed into Symantec (2004) and then Broadcom; www.brightmail.com 301-redirects to www.broadcom.com and brightmail.com does not resolve, so no independent API surface exists.
  evidence:
  - status: 301
    url: http://www.brightmail.com
  - status: 0
    url: https://brightmail.com
  reason: defunct
  state: none
created: '2026-07-17'
description: Brightmail was an email anti-spam software company founded in 1998 by Sunil Paul, best known for its network of "spam probe" honeypot email addresses that fed real-time anti-spam filtering rules to enterprise mail servers. Symantec acquired Brightmail in 2004 for roughly $370 million, and the technology shipped for years as Symantec Brightmail AntiSpam and later Symantec Mail Security; Symantec's enterprise security business was subsequently acquired by Broadcom in 2019. Brightmail today is a defunct brand with no independent developer program or public API surface — www.brightmail.com redirects to broadcom.com and the brightmail.com apex domain no longer resolves. This profile is retained for historical/network completeness rather than active API enrichment.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/brightmail.png
layout: provider
modified: '2026-11-25'
name: Brightmail
nav: Providers
network: true
overview: Brightmail is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Email, Anti-Spam, Email Security, and Security.
random_paper: 19
score:
  band: minimal
  composite: 0.0
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 0.0
    operational_transparency: 0.0
  lifecycle: defunct
  previous_composite: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/brightmail/brightmail-2026-07-25T203848.png
security:
- kind: domain-security
  name: Brightmail Domain Security
  slug: brightmail-domain-security
  summary_line: DMARC
slug: brightmail
tags:
- Company
- Email
- Anti-Spam
- Email Security
- Security
- Messaging
- Defunct
- Acquired
website: http://www.brightmail.com
---
