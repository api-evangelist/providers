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
    agent_skills: partial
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
  score: 1.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Guardrail API that inspects LLM prompts and responses for prompt injection, jailbreaks, PII and secret leakage and harmful content. Reached on a customer-specific tenant host (for example eu.prompt.se
  name: Prompt Security Protect API
  slug: prompt-security-protect-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/prompt-security/hosts/prompt-security-hosts.yml
  title: ''
  type: Hosts
  url: hosts/prompt-security-hosts.yml
- group: build
  href: https://artifacts.apis.io/prompt-security/integrations/prompt-security-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/prompt-security-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/prompt-security/vendors/prompt-security-vendors.yml
  title: ''
  type: Vendors
  url: vendors/prompt-security-vendors.yml
- group: build
  href: https://artifacts.apis.io/prompt-security/packages/prompt-security-packages.yml
  title: ''
  type: SDKs
  url: packages/prompt-security-packages.yml
- group: build
  href: https://artifacts.apis.io/prompt-security/packages/prompt-security-packages.yml
  title: ''
  type: Packages
  url: packages/prompt-security-packages.yml
- group: auth
  href: https://artifacts.apis.io/prompt-security/security/prompt-security-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/prompt-security-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://prompt.security
- group: company
  title: ''
  type: Blog
  url: https://prompt.security/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/prompt-security
- group: start
  title: ''
  type: Login
  url: https://prompt.security/sign-in
- group: operate
  title: ''
  type: StatusPage
  url: https://status.prompt.security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sentinelone.com/legal/privacy-notice/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sentinelone.com/legal/master-subscription-agreement/
coverage:
  checked: '2026-12-09'
  detail: Prompt Security (SentinelOne) serves its Protect API on per-customer tenant hosts such as eu.prompt.security and publishes no public API reference, OpenAPI, llms.txt or docs host; support.prompt.security answers 403 and the site has no docs path.
  evidence:
  - status: 404
    url: https://prompt.security/docs
  - status: 404
    url: https://prompt.security/llms.txt
  - status: 403
    url: https://support.prompt.security
  - status: 200
    url: https://eu.prompt.security
  reason: customer-only-docs
  state: gated
created: '2026-12-09'
description: 'Prompt Security, now part of SentinelOne, is an AI security platform that protects enterprise use of generative AI: employee AI usage, homegrown LLM applications, AI code assistants and agentic AI, with guardrails against prompt injection, jailbreaks, data leakage and harmful content. Its Protect API is reached on customer-specific tenant hosts and documented to customers only; publicly it ships open-source tooling such as the prompt fuzzer (ps-fuzz) and the ClawSec agent security skill suite.'
image: https://cdn.prod.website-files.com/6a611a0f9b2f5a421e1295f8/6a9821b422982e793adb1437_OPEN%20GRAPH.png
layout: provider
modified: '2026-12-09'
name: Prompt Security
nav: Providers
network: true
overview: 'Prompt Security is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, AI Security, LLM Security, Prompt Injection, and Guardrails.


  Prompt Security''s developer surface includes engineering blog and 12 more developer resources.'
random_paper: 7
score:
  band: emerging
  composite: 17.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.87
      facet: regulatory
      mean: 17.9
      score: 12.1
      weight: 0.15
    base: 18.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.47
  coverage:
    artifact_dirs: 6
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 66.1
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance: null
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 12.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Prompt Security Domain Security
  slug: prompt-security-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: prompt-security
tags:
- Company
- AI Security
- LLM Security
- Prompt Injection
- Guardrails
- Generative AI
- Cybersecurity
website: https://prompt.security
---
