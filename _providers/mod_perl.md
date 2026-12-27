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
    operation_distinctiveness: distinct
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: mod_perl API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-21); not the provider's own document.
  name: mod_perl API
  slug: mod_perl-api
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/mod_perl/well-known/mod_perl-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/mod_perl-www-security.txt
- group: design
  href: https://artifacts.apis.io/mod_perl/rules/mod_perl-rules.yml
  title: ''
  type: Spectral
  url: rules/mod_perl-rules.yml
- group: design
  href: https://artifacts.apis.io/mod_perl/vocabulary/mod_perl-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mod_perl-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/mod_perl/conformance/mod_perl-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mod_perl-conformance.yml
- group: auth
  href: https://artifacts.apis.io/mod_perl/well-known/mod_perl-apache-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/mod_perl-apache-security.txt
- group: agent
  href: https://artifacts.apis.io/mod_perl/well-known/mod_perl-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mod_perl-well-known.yml
- group: other
  href: https://artifacts.apis.io/mod_perl/hosts/mod_perl-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/mod_perl-hosts.yml
- group: other
  href: https://artifacts.apis.io/mod_perl/vendors/mod_perl-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/mod_perl-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://perl.apache.org/help/index.html
- group: operate
  title: ''
  type: StatusPage
  url: https://status.apache.org/
- group: auth
  title: ''
  type: Security
  url: https://www.apache.org/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://privacy.apache.org/policies/privacy-policy-public.html
- group: company
  title: ''
  type: Blog
  url: https://security.apache.org/blog
- group: auth
  href: https://artifacts.apis.io/mod_perl/security/mod_perl-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/mod_perl-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/mod_perl/security/mod_perl-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mod_perl-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://perl.apache.org/
- group: docs
  title: ''
  type: Documentation
  url: https://perl.apache.org/docs/index.html
- group: build
  title: ''
  type: Source Code
  url: https://github.com/Apache/mod_perl
coverage:
  checked: '2026-12-21'
  detail: Documentation is public HTML but provides no machine‑readable OpenAPI, AsyncAPI, GraphQL, or other contract.
  evidence:
  - status: 200
    url: https://perl.apache.org/docs/index.html
  reason: no-machine-readable-spec
  state: unreadable
created: '2025-01-01'
description: mod_perl is an Apache HTTP Server module that embeds a Perl interpreter directly into the Apache web server, allowing developers to write high‑performance Perl‑based web applications and CGI scripts. It provides a persistent Perl environment within the server process, reducing the overhead of starting a separate interpreter for each request and enabling tighter integration with Apache’s request handling. The project is maintained by the Apache Software Foundation and is released under the Apache License, offering an open‑source solution for extending Apache with Perl functionality.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/mod_perl.png
layout: provider
modified: '2026-04-28'
name: mod_perl
nav: Providers
network: true
overview: 'mod_perl is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Apache, Mod Perl, Perl, Web Server, and CGI.


  The mod_perl catalog on APIs.io includes 1 Spectral governance ruleset.


  mod_perl''s developer surface includes support, engineering blog, documentation, and 15 more developer resources.'
random_paper: 10
rules:
- authorship: generated
  effective_rule_count: 64
  extends:
  - spectral:oas
  name: mod_perl API Rules
  rule_count: 23
  severity_counts:
    error: 21
    hint: 0
    info: 1
    warn: 1
  slug: mod_perl-rules
score:
  band: emerging
  composite: 22.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.32
      facet: regulatory
      mean: 15.1
      score: 23.9
      weight: 0.15
    base: 20.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.1
  coverage:
    artifact_dirs: 14
    catalog_earned: 37.8
    catalog_earned_first_party: 0.0
    catalog_gap: 77.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 14.4
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 10.7
    developer_ergonomics: 16.3
    discoverability: 67.9
    operational_transparency: 28.6
  previous_composite: 7.7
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
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mod_perl/mod_perl-2026-06-20T185643.png
security:
- kind: domain-security
  name: mod_perl Domain Security
  slug: mod_perl-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: mod_perl Vulnerability Disclosure
  slug: mod_perl-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: mod_perl
tags:
- Apache
- Mod Perl
- Perl
- Web Server
- CGI
website: https://perl.apache.org/
---
