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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://hyground.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://hyground.ai/product/overview
- group: company
  title: ''
  type: Blog
  url: https://hyground.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://hyground.ai/pricing
- group: start
  title: ''
  type: Sandbox
  url: https://hyground.ai/try-hyground-sandbox
- group: operate
  title: ''
  type: Support
  url: https://hyground.ai/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hyground.ai/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hyground.ai/privacy-policy
- group: auth
  title: ''
  type: Compliance
  url: https://hyground.ai/product/security
- group: design
  href: https://artifacts.apis.io/hyground/conformance/hyground-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hyground-conformance.yml
- group: auth
  href: https://artifacts.apis.io/hyground/security/hyground-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hyground-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/hyground/llms/hyground-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hyground-llms.txt
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/hyground
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@Hyground-GmbH
- group: commercial
  href: https://artifacts.apis.io/hyground/terms/hyground-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/hyground-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/hyground/privacy/hyground-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/hyground-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/hyground/eligibility/hyground-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/hyground-eligibility.yml
created: '2026-07-17'
description: Hyground GmbH (Hamburg, Germany) builds a sovereign, self-hosted AI SRE (Site Reliability Engineering) agent for European enterprises. The multi-agent platform deploys as a Kubernetes-native Helm chart inside the customer's own perimeter and correlates Kubernetes, observability (Prometheus, Loki, Elasticsearch), cloud (AWS/Azure/GCP), CI/CD, and ticketing data to produce evidence-backed root cause analysis, autonomous incident response, and scheduled operations work such as CVE blast-radius mapping, RBAC drift audits, cluster right-sizing, and cost triage. It runs read-only by default, is bring-your-own-model (Azure OpenAI, Anthropic Claude, Gemini, Bedrock, Ollama), and keeps all data in-cluster with no external egress, targeting GDPR, BaFin, DORA, and NIS2 compliance requirements. Backed by partech; raised a EUR 3M pre-seed round.
image: https://hyground.ai/uploads/hyground_og_img_f5c8198dfa.webp
layout: provider
modified: '2026-07-19'
name: Hyground
nav: Providers
network: true
overview: 'Hyground is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Site Reliability Engineering, DevOps, and Kubernetes.


  Hyground''s developer surface includes documentation, engineering blog, pricing, sandbox, support, YouTube channel, and 11 more developer resources.'
random_paper: 0
score:
  band: emerging
  composite: 21.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.53
      facet: regulatory
      mean: 15.1
      score: 18.6
      weight: 0.15
    base: 20.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.43
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
  previous_composite: 21.4
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: dora
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: EU
      standard: nis2
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hyground/hyground-2026-07-25T221838.png
security:
- kind: domain-security
  name: Hyground Domain Security
  slug: hyground-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: hyground
tags:
- Company
- Artificial Intelligence
- Site Reliability Engineering
- DevOps
- Kubernetes
- Incident Response
- Observability
- AIOps
- Compliance
- Europe
- Incident Management
website: https://hyground.ai/
---
