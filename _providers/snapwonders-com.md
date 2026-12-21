---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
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
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: verified
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 50.4
  scored_at: '2026-12-20'
agentic_access:
- acting_count: 13
  human_in_the_loop: 0
  name: SNAPWONDERS Agentic Access
  operation_count: 33
  slug: snapwonders-com-agentic-access
  summary_line: 33 operations · 13 acting
api_count: 3
apis:
- baseURL: https://snapwonders.com
  baseurl_source: declared
  description: '**Analyse images and videos for forensic integrity.** Detects faces, text regions, watermarks, and manipulation artefacts. Returns a per-file forensic grade (A–F) with detailed counts. All endpoints r'
  name: snapwonders-com Analyse API
  slug: snapwonders-com-analyse-api
- baseURL: https://snapwonders.com
  baseurl_source: declared
  description: '**Convert images, videos, and PDFs to different formats.** Supports format conversion, quality control, image resize, video resolution cap, metadata stripping, and PDF-to-image rendering. All endpoint'
  name: snapwonders-com Convert API
  slug: snapwonders-com-convert-api
- baseURL: https://snapwonders.com
  baseurl_source: declared
  description: '**Conceal content inside a cover image.** The output is a stego image visually identical to the original cover that carries an encrypted hidden payload. All endpoints require `X-Api-Key`. **Workflow —'
  name: snapwonders-com Hide API
  slug: snapwonders-com-hide-api
- baseURL: https://snapwonders.com
  baseurl_source: declared
  description: Model Context Protocol endpoint for AI agent integration. 19 tools across steganography (`vaultify_*`), forensic analysis (`snapwonders_analyse_*`), and media conversion (`snapwonders_convert_*`). `X-
  name: snapwonders-com MCP API
  slug: snapwonders-com-mcp-api
- baseURL: https://snapwonders.com
  baseurl_source: declared
  description: '**Start here.** One request per file: `POST /api/upload` with the file as the request body and four plain headers (`X-Api-Key`, `X-Upload-Uid`, `X-Filename`, `Content-Type`). No protocol to implement,'
  name: snapwonders-com Media Upload - Direct API
  slug: snapwonders-com-media-upload-direct-api
- baseURL: https://snapwonders.com
  baseurl_source: declared
  description: 'The [TUS](https://tus.io) resumable protocol at `/api/tus` — several requests per file: `POST` to create the upload, `PATCH` to send chunks, `HEAD` to query the offset and resume. More work to impleme'
  name: snapwonders-com Media Upload - TUS Resumable API
  slug: snapwonders-com-media-upload-tus-resumable-api
- baseURL: https://snapwonders.com
  baseurl_source: declared
  description: '**Extract hidden content from a stego image.** Requires the same password used when the content was originally hidden. All endpoints require `X-Api-Key`. **Workflow — 6 steps:** **Step 1 — Create a se'
  name: snapwonders-com Reveal API
  slug: snapwonders-com-reveal-api
- baseURL: https://snapwonders.com
  baseurl_source: declared
  conformant_ops: 1
  description: Service health endpoint. No authentication required.
  name: snapwonders-com Status API
  slug: snapwonders-com-status-api
artifact_total: 20
common:
- group: operate
  href: https://artifacts.apis.io/snapwonders-com/rate-limits/snapwonders-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/snapwonders-com-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/snapwonders-com/conventions/snapwonders-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/snapwonders-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/snapwonders-com/conventions/snapwonders-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/snapwonders-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/snapwonders-com/json-ld/snapwonders-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/snapwonders-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/snapwonders-com/data-model/snapwonders-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/snapwonders-com-data-model.yml
- group: other
  href: https://artifacts.apis.io/snapwonders-com/capabilities/snapwonders-com-capability-edges.yml
  title: snapwonders-com Business Capability Map
  type: CapabilityMap
  url: capabilities/snapwonders-com-capability-edges.yml
- group: build
  href: https://artifacts.apis.io/snapwonders-com/integrations/snapwonders-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/snapwonders-com-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/snapwonders-com/agentic-access/snapwonders-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/snapwonders-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/snapwonders-com/rules/snapwonders-com-rules.yml
  title: ''
  type: Spectral
  url: rules/snapwonders-com-rules.yml
- group: design
  href: https://artifacts.apis.io/snapwonders-com/vocabulary/snapwonders-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/snapwonders-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/snapwonders-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  title: ''
  type: Security
  url: https://snapwonders.com/vulnerability-disclosure-policy
- group: auth
  href: https://artifacts.apis.io/snapwonders-com/authentication/snapwonders-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/snapwonders-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/snapwonders-com/errors/snapwonders-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/snapwonders-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/snapwonders-com/conformance/snapwonders-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/snapwonders-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/snapwonders-com/llms/snapwonders-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/snapwonders-com-llms.txt
- group: build
  href: https://artifacts.apis.io/snapwonders-com/mcp/snapwonders-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/snapwonders-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/snapwonders-com/mcp/snapwonders-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/snapwonders-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/snapwonders-com/well-known/snapwonders-com-vaultify-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/snapwonders-com-vaultify-security.txt
- group: auth
  href: https://artifacts.apis.io/snapwonders-com/well-known/snapwonders-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/snapwonders-com-security.txt
- group: agent
  href: https://artifacts.apis.io/snapwonders-com/well-known/snapwonders-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/snapwonders-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/snapwonders-com/hosts/snapwonders-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/snapwonders-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/snapwonders-com/vendors/snapwonders-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/snapwonders-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/snapwonders-com/packages/snapwonders-com-packages.yml
  title: ''
  type: SDKs
  url: packages/snapwonders-com-packages.yml
- group: build
  href: https://artifacts.apis.io/snapwonders-com/packages/snapwonders-com-packages.yml
  title: ''
  type: Packages
  url: packages/snapwonders-com-packages.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://snapwonders.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://snapwonders.com/news
- group: auth
  href: https://artifacts.apis.io/snapwonders-com/security/snapwonders-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/snapwonders-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/snapwonders-com/security/snapwonders-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/snapwonders-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://snapwonders.com/
- group: docs
  title: ''
  type: Documentation
  url: https://snapwonders.com/developers
- group: docs
  title: ''
  type: APIReference
  url: https://snapwonders.com/api
- group: start
  title: ''
  type: GettingStarted
  url: https://snapwonders.com/developers#getting-started
- group: start
  title: ''
  type: DeveloperPortal
  url: https://snapwonders.com/developers
- group: commercial
  title: ''
  type: Pricing
  url: https://snapwonders.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://snapwonders.com/terms-of-service
- group: start
  title: ''
  type: SignUp
  url: https://snapwonders.com/signup
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/snapWONDERS
- group: commercial
  href: https://artifacts.apis.io/snapwonders-com/terms/snapwonders-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/snapwonders-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/snapwonders-com/privacy/snapwonders-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/snapwonders-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/snapwonders-com/eligibility/snapwonders-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/snapwonders-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/snapwonders-com/ai-preferences/snapwonders-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/snapwonders-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/snapwonders-com/data-license/snapwonders-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/snapwonders-com-data-license.yml
created: '2026-10-30'
description: snapWONDERS provides free photo and video forensics tools that expose GPS data, device fingerprints, and metadata. It also offers Vaultify, a steganography service that hides any file inside a photo or video using military‑grade encryption. The platform operates over clearnet, Tor, and I2P, offering REST and MCP APIs for forensic analysis, steganography, and media conversion, with open‑source SDKs for Python, JavaScript, PHP, and Go.
image: https://snapwonders.com/images/og/og-snapwonders.png
jsonld:
- class_count: 1
  name: Snapwonders Com Context
  property_count: 3
  slug: snapwonders-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at snapwonders.com requiring an API key.
  name: SNAPWONDERS MCP Server
  slug: snapwonders-com-mcp-yml
modified: '2026-12-17'
name: SNAPWONDERS
nav: Providers
network: true
overview: 'SNAPWONDERS publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including snapwonders-com Analyse API, snapwonders-com Convert API, snapwonders-com Hide API, and 5 more. Tagged areas include Forensics, Steganography, Media Conversion, Privacy, and Open Source.


  The SNAPWONDERS catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  SNAPWONDERS''s developer surface includes authentication, documentation, API reference, getting-started guide, pricing, signup flow, and 37 more developer resources.'
plans:
- name: SNAPWONDERS Plans Pricing
  plan_count: 0
  slug: snapwonders-com-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 1
  name: SNAPWONDERS Rate Limits
  slug: snapwonders-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: SNAPWONDERS API Rules
  rule_count: 60
  severity_counts:
    error: 47
    hint: 0
    info: 2
    warn: 11
  slug: snapwonders-com-rules
score:
  band: developing
  composite: 52.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.7
      facet: regulatory
      mean: 15.1
      score: 33.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.94
  coverage:
    artifact_dirs: 38
    catalog_earned: 52.8
    catalog_earned_first_party: 0.0
    catalog_gap: 62.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 2.4
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 56.1
    developer_ergonomics: 62.1
    discoverability: 91.7
    operational_transparency: 19.0
  previous_composite: 50.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.1
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/snapwonders-com/snapwonders-com-2026-11-03T143410.png
security:
- kind: authentication
  name: SNAPWONDERS Authentication
  slug: snapwonders-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: SNAPWONDERS Domain Security
  slug: snapwonders-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: SNAPWONDERS Vulnerability Disclosure
  slug: snapwonders-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: analyse
  slug: snapwonders-com-analyse
- name: convert
  slug: snapwonders-com-convert
- name: vaultify
  slug: snapwonders-com-vaultify
slug: snapwonders-com
tags:
- Forensics
- Steganography
- Media Conversion
- Privacy
- Open Source
website: https://snapwonders.com/
---
