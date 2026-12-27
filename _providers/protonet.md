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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: operate
  href: https://artifacts.apis.io/protonet/changelog/protonet-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/protonet-changelog.yml
- group: design
  href: https://artifacts.apis.io/protonet/conformance/protonet-conformance.yml
  title: ''
  type: Conformance
  url: conformance/protonet-conformance.yml
- group: other
  href: https://artifacts.apis.io/protonet/hosts/protonet-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/protonet-hosts.yml
- group: other
  href: https://artifacts.apis.io/protonet/vendors/protonet-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/protonet-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://protonet.com/
- group: company
  title: ''
  type: Blog
  url: https://protonet.com/blog/
- group: operate
  title: ''
  type: ChangeLog
  url: https://support.protonet.info/en/news/cat-news/release-notes-en/release-notes-soul-en/
- group: operate
  title: ''
  type: Support
  url: https://support.protonet.info/en/
- group: company
  title: ''
  type: Newsroom
  url: https://protonet.com/company/news/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://protonet.com/legal/terms-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://protonet.com/legal/privacy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/protonet
- group: operate
  title: ''
  type: FAQ
  url: https://protonet.com/resources/faq/
- group: auth
  href: https://artifacts.apis.io/protonet/security/protonet-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/protonet-domain-security.yml
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://protonet.com/legal/privacy/
coverage:
  checked: '2026-12-23'
  detail: Protonet sells SOUL as a self-hosted on-premise server; protonet.com and support.protonet.info document only end-user features and client protocols (CalDAV, WebDAV, SMB, AFP) on each customer's own box, with no developer docs, API reference or contract, and the only client library is the 2012 protolink Ruby gem.
  evidence:
  - status: 200
    url: https://protonet.com/
  - status: 200
    url: https://protonet.com/resources/faq/
  - status: 200
    url: https://support.protonet.info/en/faq/cat-faq/protonet-soul-en/caldav-en/
  - status: 200
    url: https://console.protonet.info/login
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: 'Protonet, Inc. makes Protonet SOUL, an on-premise private cloud server and collaboration suite (group and one-on-one chat, video chat, to-do lists, file management and a syncable calendar) sold as a self-hosted appliance, with Protonet Messenger apps for iOS and Android. The company, founded by Ali Jelveh in Hamburg and now operating as a US corporation with German operations, publishes no public web API: customer boxes expose standard protocols (CalDAV, WebDAV, SMB, AFP), and its only published client library is the legacy protolink Ruby gem from 2012.'
layout: provider
modified: '2026-12-23'
name: Protonet
nav: Providers
network: true
overview: 'Protonet is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Collaboration, Private Cloud, On-Premises, and File Sharing.


  Protonet''s developer surface includes changelog, engineering blog, support, FAQ, and 11 more developer resources.'
plans:
- name: Protonet Plans Pricing
  plan_count: 0
  slug: protonet-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 0
  name: Protonet Rate Limits
  slug: protonet-rate-limits
score:
  band: emerging
  composite: 14.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.27
      facet: regulatory
      mean: 15.1
      score: 16.9
      weight: 0.15
    base: 14.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.36
  coverage:
    artifact_dirs: 11
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 46.4
    operational_transparency: 19.0
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Protonet Domain Security
  slug: protonet-domain-security
  summary_line: TLSv1.3
slug: protonet
tags:
- Company
- Collaboration
- Private Cloud
- On-Premises
- File Sharing
- Team Chat
- Self-Hosted
website: https://protonet.com/
---
