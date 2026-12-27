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
api_count: 1
apis:
- description: Postfix implements SMTP (RFC 5321) for sending and receiving electronic mail, with submission (port 587), SMTPS (port 465), and standard SMTP (port 25) endpoints. There is no public HTTP/REST API; int
  name: Postfix SMTP
  slug: smtp
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/postfix/security/postfix-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/postfix-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/postfix/security/postfix-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/postfix-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.postfix.org
- group: docs
  title: ''
  type: Documentation
  url: https://www.postfix.org/documentation.html
- group: other
  title: ''
  type: Download
  url: https://www.postfix.org/download.html
- group: build
  title: ''
  type: Source Code
  url: https://github.com/vdukhovni/postfix
- group: other
  title: ''
  type: Mailing Lists
  url: https://www.postfix.org/lists.html
- group: auth
  title: ''
  type: Security
  url: https://www.postfix.org/security.html
- group: commercial
  title: ''
  type: License
  url: https://www.postfix.org/license.html
- group: other
  title: ''
  type: Wikipedia
  url: https://en.wikipedia.org/wiki/Postfix_(software)
created: '2026-05-11'
description: Postfix is a free, open source mail transfer agent (MTA) originally written by Wietse Venema at IBM Research as a fast, secure, and easy-to-administer alternative to Sendmail. It runs on UNIX-like systems including Linux, BSD, and macOS, routing and delivering email over SMTP with extensive support for TLS, SASL, DKIM/SPF/DMARC integration, content filtering, and policy delegation. Postfix is administered via configuration files (main.cf, master.cf) and command-line tools rather than a public HTTP API, and is one of the most widely deployed mail servers on the internet.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/postfix.png
layout: provider
modified: '2026-05-11'
name: Postfix
nav: Providers
network: true
overview: 'Postfix is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Email, Mail Server, MTA, SMTP, and Open Source.


  Postfix''s developer surface includes documentation and 9 more developer resources.'
random_paper: 21
score:
  band: minimal
  composite: 9.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 15.1
      score: 13.3
      weight: 0.15
    base: 9.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.16
  coverage:
    artifact_dirs: 3
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 57.1
    operational_transparency: 14.3
  previous_composite: 9.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/postfix/postfix-2026-06-20T191954.png
security:
- kind: domain-security
  name: Postfix Domain Security
  slug: postfix-domain-security
  summary_line: TLSv1.3 · DNSSEC
- kind: vulnerability-disclosure
  name: Postfix Vulnerability Disclosure
  slug: postfix-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: postfix
tags:
- Email
- Mail Server
- MTA
- SMTP
- Open Source
- Infrastructure
website: https://www.postfix.org
---
