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
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: half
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
  score: 11.1
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: The Clearview AI facial recognition platform provides image-based identity matching backed by an indexed corpus of publicly available imagery. Access is restricted to vetted government, law enforcemen
  name: Clearview AI Facial Recognition Platform
  slug: facial-recognition
- description: 'Clearview AI offers investigation tooling for vetted law enforcement and public-safety users that surfaces matching imagery and source links for an uploaded probe image. Workflow tooling is delivered '
  name: Clearview AI Investigation Tools
  slug: investigation-tools
- description: Clearview AI markets identity-verification capabilities to regulated financial-services customers for fraud prevention, KYC enrichment, and investigative review. Integration is delivered as a vendor-m
  name: Clearview AI Financial Services
  slug: financial-services
artifact_total: 7
common:
- group: auth
  href: https://artifacts.apis.io/clearview-ai/security/clearview-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/clearview-ai-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/clearviewai
- group: company
  title: ''
  type: Website
  url: https://www.clearview.ai/
- group: company
  title: ''
  type: About
  url: https://www.clearview.ai/about-us
- group: other
  title: ''
  type: Transparency
  url: https://www.clearview.ai/post/transparency-report
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.clearview.ai/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.clearview.ai/terms-of-service
- group: operate
  title: ''
  type: Contact
  url: https://www.clearview.ai/contact
- group: company
  title: ''
  type: News
  url: https://www.clearview.ai/news
- group: design
  href: https://artifacts.apis.io/clearview-ai/json-ld/clearview-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/clearview-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/clearview-ai/rules/clearview-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/clearview-ai-rules.yml
- group: agent
  title: ''
  type: LlmsText
  url: https://clearview.ai/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://www.clearview.ai/blog-feed.xml
created: '2024-01-01'
description: Clearview AI is a U.S.-based facial recognition company providing identity verification, investigative search, and biometric matching services primarily to law enforcement, government agencies, and approved financial sector customers. The platform indexes publicly available images and exposes proprietary facial recognition technology through a controlled, customer-vetted developer surface. Public technical documentation of the API is intentionally limited; access is gated, and integrations are scoped through customer agreements with strict use-case, audit, and transparency requirements.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/clearview-ai.png
jsonld:
- class_count: 0
  name: Clearview Ai Context
  property_count: 4
  slug: clearview-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at www.clearview.ai over HTTP; 10 tools listed.
  name: Clearview AI MCP Server
  slug: clearview-ai
modified: '2026-04-23'
name: Clearview AI
nav: Providers
network: true
overview: 'Clearview AI is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Biometrics, Facial Recognition, Identity, Investigations, and Law Enforcement.


  The Clearview AI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Clearview AI''s developer surface includes product news, engineering blog, and 11 more developer resources.'
random_paper: 9
rules:
- authorship: unmarked
  effective_rule_count: 49
  extends:
  - spectral:oas
  name: Clearview AI API Rules
  rule_count: 8
  severity_counts:
    error: 4
    hint: 0
    info: 0
    warn: 4
  slug: clearview-ai-rules
score:
  band: emerging
  composite: 15.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.46
      facet: regulatory
      mean: 17.9
      score: 14.8
      weight: 0.15
    base: 16.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.93
  coverage:
    artifact_dirs: 11
    catalog_earned: 43.8
    catalog_earned_first_party: 0.0
    catalog_gap: 71.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 11.4
    contract_quality: 7.9
    developer_ergonomics: 11.6
    discoverability: 73.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 15.9
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 14.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/clearview-ai/clearview-ai-2026-06-20T174501.png
security:
- kind: domain-security
  name: Clearview AI Domain Security
  slug: clearview-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: clearview-ai
tags:
- Biometrics
- Facial Recognition
- Identity
- Investigations
- Law Enforcement
- Surveillance
website: https://www.clearview.ai/
---
