---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 11
  human_in_the_loop: 0
  name: FFraud Agentic Access
  operation_count: 25
  slug: ffraud-com-agentic-access
  summary_line: 25 operations · 11 acting
api_count: 1
apis:
- baseURL: https://api.ffraud.com
  baseurl_source: declared
  description: API keys and usage. Requires a free account.
  name: FFraud Account API
  slug: ffraud-com-account-api
- baseURL: https://api.ffraud.com
  baseurl_source: declared
  description: Report abusive IPs and read the community database. No account needed to report.
  name: FFraud Community API
  slug: ffraud-com-community-api
- baseURL: https://api.ffraud.com
  baseurl_source: declared
  description: Drop-in replacements for AbuseIPDB, IPQualityScore, and ipinfo.
  name: FFraud Compatibility API
  slug: ffraud-com-compatibility-api
- baseURL: https://api.ffraud.com
  baseurl_source: declared
  description: A stable ID and a risk score for every device on your site.
  name: FFraud Device API
  slug: ffraud-com-device-api
- baseURL: https://api.ffraud.com
  baseurl_source: declared
  description: Domain reputation.
  name: FFraud Domain API
  slug: ffraud-com-domain-api
- baseURL: https://api.ffraud.com
  baseurl_source: declared
  description: Temporary, alias and abusive email detection, typo suggestions and mail servers.
  name: FFraud Email API
  slug: ffraud-com-email-api
- baseURL: https://api.ffraud.com
  baseurl_source: declared
  description: IP fraud intelligence lookups.
  name: FFraud IP API
  slug: ffraud-com-ip-api
- baseURL: https://api.ffraud.com
  baseurl_source: declared
  description: Health and live counts.
  name: FFraud System API
  slug: ffraud-com-system-api
artifact_total: 22
common:
- group: agent
  href: https://artifacts.apis.io/ffraud-com/agentic-access/ffraud-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ffraud-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/ffraud-com/rate-limits/ffraud-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ffraud-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ffraud-com/plans/ffraud-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ffraud-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/ffraud-com/rules/ffraud-com-rules.yml
  title: ''
  type: Spectral
  url: rules/ffraud-com-rules.yml
- group: design
  href: https://artifacts.apis.io/ffraud-com/json-ld/ffraud-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ffraud-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/ffraud-com/vocabulary/ffraud-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ffraud-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/ffraud-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/ffraud-com/data-model/ffraud-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ffraud-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/ffraud-com/authentication/ffraud-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ffraud-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/ffraud-com/errors/ffraud-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ffraud-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ffraud-com/conformance/ffraud-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ffraud-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ffraud-com/llms/ffraud-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ffraud-com-llms.txt
- group: other
  href: https://artifacts.apis.io/ffraud-com/hosts/ffraud-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ffraud-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/ffraud-com/vendors/ffraud-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ffraud-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ffraud.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ffraud.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://ffraud.com/pricing
- group: start
  title: ''
  type: Login
  url: https://ffraud.com/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/FFraud-com
- group: company
  title: ''
  type: Blog
  url: https://ffraud.com/blog
- group: docs
  title: ''
  type: APIReference
  url: https://ffraud.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/ffraud-com/security/ffraud-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ffraud-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ffraud.com
- group: docs
  title: ''
  type: Documentation
  url: https://ffraud.com/docs
created: '2026-11-09'
description: FFraud provides a free, open fraud detection API that scores IP addresses, email addresses, and device identifiers. It identifies VPNs, proxies, Tor exits, disposable email domains, and device fingerprints, returning a numeric risk score and detailed flags. The service is offered without usage caps, no credit‑card required, and includes a public blocklist as MIT‑licensed data. Documentation, pricing, and terms are openly available on the site.
image: https://ffraud.com/main/og-card.png
json_schemas:
- name: DomainResponse
  property_count: 10
  slug: ffraud-com-domain-response
- name: EmailReportRequest
  property_count: 3
  slug: ffraud-com-email-report-request
- name: EmailResponse
  property_count: 24
  slug: ffraud-com-email-response
- name: IpResponse
  property_count: 51
  slug: ffraud-com-ip-response
- name: ReportRequest
  property_count: 4
  slug: ffraud-com-report-request
- name: Report
  property_count: 8
  slug: ffraud-com-report
jsonld:
- class_count: 23
  name: Ffraud Com Context
  property_count: 123
  slug: ffraud-com-context
layout: provider
modified: '2026-11-09'
name: FFraud
nav: Providers
network: true
overview: 'FFraud publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Account API, Community API, Compatibility API, and 5 more. Tagged areas include Fraud Prevention, IP Lookup, Email Verification, Device Fingerprinting, and Open Data.


  The FFraud catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  FFraud''s developer surface includes authentication, pricing, engineering blog, API reference, documentation, and 19 more developer resources.'
plans:
- name: FFraud Plans Pricing
  plan_count: 1
  slug: ffraud-com-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 2
  name: FFraud Rate Limits
  slug: ffraud-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: FFraud API Rules
  rule_count: 65
  severity_counts:
    error: 57
    hint: 0
    info: 2
    warn: 6
  slug: ffraud-com-rules
score:
  band: developing
  composite: 50.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.98
      facet: regulatory
      mean: 13.3
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.35
  coverage:
    artifact_dirs: 23
    catalog_earned: 78.8
    catalog_earned_first_party: 16.0
    catalog_gap: 36.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 35.6
    contract_quality: 69.8
    developer_ergonomics: 36.5
    discoverability: 73.2
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 50.3
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: FFraud Authentication
  slug: ffraud-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: FFraud Domain Security
  slug: ffraud-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: basic
  slug: ffraud-com-basic
  url: https://artifacts.apis.io/ffraud-com/skills/ffraud-com-basic.md
slug: ffraud-com
tags:
- Fraud Prevention
- IP Lookup
- Email Verification
- Device Fingerprinting
- Open Data
website: https://ffraud.com
---
