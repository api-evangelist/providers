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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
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
  score: 22.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: NSLookup.io Agentic Access
  operation_count: 12
  slug: nslookup-io-agentic-access
  summary_line: 12 operations · 7 acting
api_count: 1
apis:
- baseURL: https://www.nslookup.io
  baseurl_source: declared
  description: DNS record lookups, propagation checks, and health reports
  name: NSLookup.io DNS API
  slug: nslookup-io-dns-api
- baseURL: https://www.nslookup.io
  baseurl_source: declared
  description: AI readiness (Generative Engine Optimization) scoring
  name: NSLookup.io GEO API
  slug: nslookup-io-geo-api
- baseURL: https://www.nslookup.io
  baseurl_source: declared
  description: Uptime and availability checks
  name: NSLookup.io Monitoring API
  slug: nslookup-io-monitoring-api
- baseURL: https://www.nslookup.io
  baseurl_source: declared
  description: SSL certificates, BIMI/VMC, security scanning, and CAA
  name: NSLookup.io Security API
  slug: nslookup-io-security-api
artifact_total: 8
common:
- group: other
  href: https://artifacts.apis.io/nslookup-io/capabilities/nslookup-io-capability-edges.yml
  title: NSLookup.io Business Capability Map
  type: CapabilityMap
  url: capabilities/nslookup-io-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/nslookup-io/agentic-access/nslookup-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/nslookup-io-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/nslookup-io/rules/nslookup-io-rules.yml
  title: ''
  type: Spectral
  url: rules/nslookup-io-rules.yml
- group: design
  href: https://artifacts.apis.io/nslookup-io/vocabulary/nslookup-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/nslookup-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/nslookup-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/nslookup-io/errors/nslookup-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/nslookup-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/nslookup-io/conformance/nslookup-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nslookup-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/nslookup-io/llms/nslookup-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nslookup-io-llms.txt
- group: other
  href: https://artifacts.apis.io/nslookup-io/hosts/nslookup-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nslookup-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/nslookup-io/vendors/nslookup-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nslookup-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/nslookup-io/packages/nslookup-io-packages.yml
  title: ''
  type: SDKs
  url: packages/nslookup-io-packages.yml
- group: build
  href: https://artifacts.apis.io/nslookup-io/packages/nslookup-io-packages.yml
  title: ''
  type: Packages
  url: packages/nslookup-io-packages.yml
- group: docs
  title: ''
  type: APIReference
  url: https://docs.nslookup.io/
- group: auth
  href: https://artifacts.apis.io/nslookup-io/security/nslookup-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nslookup-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nslookup.io/
- group: docs
  title: ''
  type: Documentation
  url: https://www.nslookup.io/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.nslookup.io/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.nslookup.io/privacy-policy/
created: '2026-11-19'
description: NSLookup.io provides a suite of fast, reliable DNS lookup tools and network utilities, allowing users to explore DNS records, nameservers, domain information, and monitor services such as SSL, uptime, and website performance. The platform offers free monitoring, DNS checking, certificate decoding, and various network diagnostics, catering to developers, sysadmins, and anyone needing detailed domain insights.
image: https://www.nslookup.io/img/social-1200x630.png
layout: provider
modified: '2026-11-19'
name: NSLookup.io
nav: Providers
network: true
overview: 'NSLookup.io publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including DNS API, GEO API, Monitoring API, and 1 more. Tagged areas include DNS, Network Tools, Monitoring, and Developers.


  The NSLookup.io catalog on APIs.io includes 1 Spectral governance ruleset.


  NSLookup.io''s developer surface includes API reference, documentation, and 16 more developer resources.'
random_paper: 32
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: NSLookup.io API Rules
  rule_count: 48
  severity_counts:
    error: 46
    hint: 0
    info: 1
    warn: 1
  slug: nslookup-io-rules
score:
  band: thin
  composite: 28.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.38
      facet: regulatory
      mean: 15.1
      score: 17.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 29.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.78
  coverage:
    artifact_dirs: 17
    catalog_earned: 37.8
    catalog_earned_first_party: 0.0
    catalog_gap: 77.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 54.0
    developer_ergonomics: 15.7
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 28.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: NSLookup.io Domain Security
  slug: nslookup-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 1
skills:
- name: nslookup-io-dns-health-audit
  slug: nslookup-io-dns-health-audit
  url: https://artifacts.apis.io/nslookup-io/skills/nslookup-io-dns-health-audit.md
slug: nslookup-io
tags:
- DNS
- Network Tools
- Monitoring
- Developers
website: https://nslookup.io/
---
