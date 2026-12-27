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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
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
  score: 19.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Asynchronous REST API for deepfake and manipulated-media detection. Request a pre-signed upload URL or submit a social-media URL, then poll for an ensemble detection verdict across image, video, audio
  name: Reality Defender Detection API
  slug: reality-defender-detection-api
artifact_total: 5
common:
- group: auth
  href: https://artifacts.apis.io/reality-defender/security/reality-defender-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/reality-defender-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.realitydefender.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.realitydefender.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.realitydefender.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.realitydefender.com/api-reference/quickstart
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.realitydefender.com/sdks/quickstart
- group: operate
  title: ''
  type: Support
  url: https://intercom.help/reality-defender/en/
- group: company
  title: ''
  type: Blog
  url: https://www.realitydefender.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Reality-Defender
- group: start
  title: ''
  type: SignUp
  url: https://app.realitydefender.ai/
- group: start
  title: ''
  type: Login
  url: https://auth.app.realitydefender.ai/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.realitydefender.com/t-c/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.realitydefender.com/terms
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.realitydefender.com/
- group: build
  href: https://artifacts.apis.io/reality-defender/packages/reality-defender-packages.yml
  title: ''
  type: Packages
  url: packages/reality-defender-packages.yml
- group: build
  href: https://artifacts.apis.io/reality-defender/packages/reality-defender-packages.yml
  title: ''
  type: SDKs
  url: packages/reality-defender-packages.yml
- group: agent
  href: https://artifacts.apis.io/reality-defender/mcp/reality-defender-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/reality-defender-mcp.yml
- group: agent
  href: https://artifacts.apis.io/reality-defender/llms/reality-defender-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/reality-defender-llms.txt
- group: agent
  href: https://artifacts.apis.io/reality-defender/well-known/reality-defender-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/reality-defender-well-known.yml
- group: auth
  href: https://artifacts.apis.io/reality-defender/authentication/reality-defender-authentication.yml
  title: ''
  type: Authentication
  url: authentication/reality-defender-authentication.yml
- group: design
  href: https://artifacts.apis.io/reality-defender/conventions/reality-defender-conventions.yml
  title: ''
  type: Conventions
  url: conventions/reality-defender-conventions.yml
- group: design
  href: https://artifacts.apis.io/reality-defender/errors/reality-defender-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/reality-defender-problem-types.yml
- group: design
  href: https://artifacts.apis.io/reality-defender/lifecycle/reality-defender-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/reality-defender-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/reality-defender/conformance/reality-defender-conformance.yml
  title: ''
  type: Conformance
  url: conformance/reality-defender-conformance.yml
- group: design
  href: https://artifacts.apis.io/reality-defender/data-model/reality-defender-data-model.yml
  title: ''
  type: DataModel
  url: data-model/reality-defender-data-model.yml
- group: agent
  href: https://artifacts.apis.io/reality-defender/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/reality-defender/terms/reality-defender-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/reality-defender-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/reality-defender/privacy/reality-defender-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/reality-defender-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/reality-defender/compliance/reality-defender-compliance.yml
  title: ''
  type: Attestations
  url: compliance/reality-defender-compliance.yml
created: '2026-07-17'
description: Reality Defender is an enterprise deepfake and AI-generated media detection platform that identifies manipulated images, video, audio, and text across calls, meetings, onboarding, and access workflows in real time. Its detection API accepts uploaded media or social-media URLs and returns an ensemble verdict aggregating multiple purpose-built detection models, letting platforms, financial institutions, and governments block deepfakes before they authorize payments, spread disinformation, or deceive AI agents. Reality Defender ships official SDKs for TypeScript, Python, Go, Rust, and Java, an open-source MCP server for agent integrations, and a Slack app. It was surfaced as a portfolio company of DCVC.
image: https://www.datocms-assets.com/157377/1744045826-og-image.jpg?auto=format&fit=max&w=1200
layout: provider
mcp_servers:
- description: MCP server; 3 tools listed.
  name: Reality Defender MCP Server
  slug: reality-defender-mcp-server
modified: '2026-07-20'
name: Reality Defender
nav: Providers
network: true
overview: 'Reality Defender is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Deepfake Detection, Artificial Intelligence, Media Authentication, and Content Moderation.


  Reality Defender''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, signup flow, authentication, and 22 more developer resources.'
random_paper: 36
score:
  band: thin
  composite: 27.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.01
      facet: regulatory
      mean: 17.9
      score: 17.8
      weight: 0.15
    base: 27.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.18
  coverage:
    artifact_dirs: 20
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 64.5
    discoverability: 71.7
    operational_transparency: 4.8
  previous_composite: 27.2
  provenance:
    conformance: derived
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 17.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/reality-defender/reality-defender-2026-09-02T153059.png
security:
- kind: authentication
  name: Reality Defender Authentication
  slug: reality-defender-authentication
  summary_line: apiKey/oauth2/openIdConnect · 2 schemes
- kind: domain-security
  name: Reality Defender Domain Security
  slug: reality-defender-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: Detect a deepfake in a media file
  slug: reality-defender-detect-media
  url: https://artifacts.apis.io/reality-defender/skills/reality-defender-detect-media.md
slug: reality-defender
tags:
- Company
- Deepfake Detection
- Artificial Intelligence
- Media Authentication
- Content Moderation
- Security
- Fraud Prevention
- Synthetic Media
- Machine Learning
website: https://www.realitydefender.com
---
