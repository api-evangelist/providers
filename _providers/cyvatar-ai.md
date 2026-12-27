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
artifact_total: 4
common:
- group: company
  title: ''
  type: Blog
  url: https://cyvatar.ai/blog/ransomware-prevention-vs-response
- group: auth
  title: ''
  type: Compliance
  url: https://cyvatar.ai/compliance-mapping.html
- group: auth
  title: ''
  type: Security
  url: https://cyvatar.ai/privacy.html
- group: agent
  href: https://artifacts.apis.io/cyvatar-ai/llms/cyvatar-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cyvatar-ai-llms.txt
- group: auth
  href: https://artifacts.apis.io/cyvatar-ai/well-known/cyvatar-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/cyvatar-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/cyvatar-ai/well-known/cyvatar-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cyvatar-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/cyvatar-ai/hosts/cyvatar-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cyvatar-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/cyvatar-ai/vendors/cyvatar-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cyvatar-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/cyvatar-ai/security/cyvatar-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/cyvatar-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/cyvatar-ai/security/cyvatar-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/cyvatar-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/cyvatar-ai/security/cyvatar-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cyvatar-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cyvatar.ai/
- group: commercial
  title: ''
  type: Pricing
  url: https://cyvatar.ai/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cyvatar.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cyvatar.ai/privacy
- group: operate
  title: ''
  type: Roadmap
  url: https://cyvatar.ai/roadmap
- group: operate
  title: ''
  type: Support
  url: https://cyvatar.ai/contact
coverage:
  checked: '2026-11-30'
  detail: The provider's documentation site provides HTML pages but no machine‑readable OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts.
  evidence:
  - status: 200
    url: https://cyvatar.ai/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-30'
description: Cyvatar.ai provides full‑stack, continuous cybersecurity remediation for enterprises. Their platform combines AI‑assisted detection with human‑directed response, offering services such as agentic vCISO, automated patch management, endpoint protection, email security, cloud security, MFA, and a 24/7 SOC. The solution delivers a cyber scorecard in seconds without needing system access, helping organizations assess exposure, decide on actions, execute remediation, enforce policies, and prove security outcomes. Cyvatar serves Fortune‑500 companies and aims to prevent ransomware, remediate vulnerabilities, and continuously protect against evolving threats.
image: https://cyvatar.ai/logos/cyvatar-og-card.png
layout: provider
modified: '2026-11-30'
name: Cyvatar.ai
nav: Providers
network: true
overview: 'Cyvatar.ai is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Cybersecurity, Managed Security Service Provider, vCISO, Endpoint Security, and Email Security.


  Cyvatar.ai''s developer surface includes engineering blog, pricing, support, and 14 more developer resources.'
plans:
- name: Cyvatar.ai Plans Pricing
  plan_count: 0
  slug: cyvatar-ai-plans-pricing
random_paper: 9
score:
  band: emerging
  composite: 19.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.71
      facet: regulatory
      mean: 15.1
      score: 26.5
      weight: 0.15
    base: 17.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.24
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 66.1
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Cyvatar.ai Domain Security
  slug: cyvatar-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Cyvatar.ai Vulnerability Disclosure
  slug: cyvatar-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Cyvatar.ai Trust Center
  slug: cyvatar-ai-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS, HIPAA, FedRAMP, GDPR
slug: cyvatar-ai
tags:
- Cybersecurity
- Managed Security Service Provider
- vCISO
- Endpoint Security
- Email Security
- Cloud Security
- Compliance Mapping
website: https://cyvatar.ai/
---
