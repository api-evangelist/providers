---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 13
  human_in_the_loop: 0
  name: Pangea Agentic Access
  operation_count: 18
  slug: pangea-agentic-access
  summary_line: 18 operations · 13 acting
api_count: 1
apis:
- baseURL: https://authn.aws.us.pangea.cloud
  baseurl_source: declared
  description: Detect and redact malicious content in LLM inputs and outputs.
  name: Pangea AI Guard API
  slug: pangea-ai-guard-api
- baseURL: https://authn.aws.us.pangea.cloud
  baseurl_source: declared
  description: Hosted authentication, user lifecycle, and session management.
  name: Pangea AuthN API
  slug: pangea-authn-api
- baseURL: https://authn.aws.us.pangea.cloud
  baseurl_source: declared
  description: Domain and URL reputation lookups.
  name: Pangea Domain Intel API
  slug: pangea-domain-intel-api
- baseURL: https://authn.aws.us.pangea.cloud
  baseurl_source: declared
  description: Scan files for malicious content.
  name: Pangea File Scan API
  slug: pangea-file-scan-api
- baseURL: https://authn.aws.us.pangea.cloud
  baseurl_source: declared
  description: IP reputation, geolocation, and VPN/proxy enrichment.
  name: Pangea IP Intel API
  slug: pangea-ip-intel-api
- baseURL: https://authn.aws.us.pangea.cloud
  baseurl_source: declared
  description: Detect and remove sensitive information from text and structured data.
  name: Pangea Redact API
  slug: pangea-redact-api
- baseURL: https://authn.aws.us.pangea.cloud
  baseurl_source: declared
  description: Tamper-proof, cryptographically verifiable audit logging.
  name: Pangea Secure Audit Log API
  slug: pangea-secure-audit-log-api
- baseURL: https://authn.aws.us.pangea.cloud
  baseurl_source: declared
  description: Secrets and cryptographic key management.
  name: Pangea Vault API
  slug: pangea-vault-api
artifact_total: 25
collections:
- collection_type: open
  name: Pangea Security Services AI Guard API
  slug: open-pangea-ai-guard-api
- collection_type: open
  name: Pangea Security Services AI Guard AuthN API
  slug: open-pangea-authn-api
- collection_type: open
  name: Pangea Security Services AI Guard Domain Intel API
  slug: open-pangea-domain-intel-api
- collection_type: open
  name: Pangea Security Services AI Guard File Scan API
  slug: open-pangea-file-scan-api
- collection_type: open
  name: Pangea Security Services AI Guard IP Intel API
  slug: open-pangea-ip-intel-api
- collection_type: open
  name: Pangea Security Services AI Guard Redact API
  slug: open-pangea-redact-api
- collection_type: open
  name: Pangea Security Services AI Guard Secure Audit Log API
  slug: open-pangea-secure-audit-log-api
- collection_type: open
  name: Pangea Security Services AI Guard Vault API
  slug: open-pangea-vault-api
- collection_type: open
  name: Pangea Security Services API
  slug: open-pangea
common:
- group: other
  href: https://artifacts.apis.io/pangea/capabilities/pangea-capability-edges.yml
  title: Pangea Business Capability Map
  type: CapabilityMap
  url: capabilities/pangea-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/pangea/agentic-access/pangea-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pangea-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/pangea/security/pangea-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/pangea-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/pangea/security/pangea-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pangea-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/pangea/authentication/pangea-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pangea-authentication.yml
- group: company
  title: ''
  type: Blog
  url: https://pangea.cloud/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/pangeacyber
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/pangeacyber
- group: company
  title: ''
  type: Website
  url: https://pangea.cloud/
- group: docs
  title: ''
  type: Documentation
  url: https://pangea.cloud/docs/
- group: commercial
  href: https://artifacts.apis.io/pangea/plans/pangea-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pangea-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/pangea/rate-limits/pangea-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/pangea-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/pangea/finops/pangea-finops.yml
  title: ''
  type: FinOps
  url: finops/pangea-finops.yml
created: '2026-06-20'
description: Pangea delivers security as a set of composable, API-first services - authentication (AuthN/AuthZ), tamper-proof Secure Audit Log, Redact, Vault, File Scan, URL/Domain/IP Intel, Embargo, Sanitize, and AI Guard / Prompt Guard - that developers call over REST with a Bearer service token to add security guardrails to applications and AI workloads.
finops:
- has_sources: true
  method: generated
  name: Pangea Finops
  primary_unit: ''
  service_category: Security
  slug: pangea-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/pangea.png
layout: provider
modified: '2026-06-20'
name: Pangea
nav: Providers
network: true
overview: 'Pangea publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including AI Guard API, AuthN API, Domain Intel API, and 5 more. Tagged areas include Security, AI Security, Authentication, Audit Logs, and Data Protection.


  The Pangea catalog on APIs.io includes 1 Spectral governance ruleset.


  Pangea''s developer surface includes authentication, engineering blog, documentation, and 10 more developer resources.'
plans:
- name: Pangea Plans Pricing
  plan_count: 3
  slug: pangea-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 5
  name: Pangea Rate Limits
  slug: pangea-rate-limits
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Pangea API Rules
  rule_count: 60
  severity_counts:
    error: 58
    hint: 0
    info: 1
    warn: 1
  slug: pangea-rules
score:
  band: thin
  composite: 31.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 33.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.92
  coverage:
    artifact_dirs: 17
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 13.6
    contract_quality: 57.6
    developer_ergonomics: 31.4
    discoverability: 66.1
    operational_transparency: 11.9
  previous_composite: 31.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/pangea/pangea-2026-06-20T191339.png
security:
- kind: authentication
  name: Pangea Authentication
  slug: pangea-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Pangea Domain Security
  slug: pangea-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Pangea Trust Center
  slug: pangea-trust-center
  summary_line: SOC 2, ISO 27001
slug: pangea
tags:
- Security
- AI Security
- Authentication
- Audit Logs
- Data Protection
website: https://pangea.cloud/
---
