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
    pagination_ratio: partial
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
  score: 25.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Cataas Agentic Access
  operation_count: 15
  slug: cataas-agentic-access
  summary_line: 15 operations · 4 acting
api_count: 4
apis:
- baseURL: https://cataas.com
  baseurl_source: spec
  description: Administrative operations on the cat catalog (admin token required)
  name: Cataas Admin API
  slug: cataas-admin-api
- baseURL: https://cataas.com
  baseurl_source: spec
  conformant_ops: 2
  description: Browse cats, tags, and stats programmatically (JSON)
  name: Cataas Catalog API
  slug: cataas-catalog-api
- baseURL: https://cataas.com
  baseurl_source: spec
  conformant_ops: 3
  description: Random and tagged cat image retrieval
  name: Cataas Cats API
  slug: cataas-cats-api
- baseURL: https://cataas.com
  baseurl_source: spec
  description: Submit a cat image (rate-limited / moderated)
  name: Cataas Upload API
  slug: cataas-upload-api
artifact_total: 45
collections:
- collection_type: open
  name: Cataas Admin API
  slug: open-cataas-admin-api
- collection_type: open
  name: Cataas Admin Catalog API
  slug: open-cataas-catalog-api
- collection_type: open
  name: Cataas Admin Cats API
  slug: open-cataas-cats-api
- collection_type: open
  name: Cataas Admin Upload API
  slug: open-cataas-upload-api
common:
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/cataas/cataas/issues
- group: agent
  href: https://artifacts.apis.io/cataas/agentic-access/cataas-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cataas-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/cataas/security/cataas-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cataas-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/cataas/authentication/cataas-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cataas-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://cataas.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/cataas
- group: build
  title: Canonical Cataas server (Node.js)
  type: GitHubRepository
  url: https://github.com/cataas/cataas
- group: build
  title: Cataas Discord bot
  type: GitHubRepository
  url: https://github.com/cataas/discord-bot
- group: build
  title: Cataas Slack slash command
  type: GitHubRepository
  url: https://github.com/cataas/slack-command
- group: build
  title: Cataas image editor library
  type: GitHubRepository
  url: https://github.com/cataas/image-editor
- group: build
  title: MCP Server (community via Pipeworx Gateway)
  type: Tools
  url: https://github.com/pipeworx-io/mcp-cataas
- group: other
  title: ''
  type: PublicAPIsListing
  url: https://github.com/public-apis/public-apis
- group: design
  href: https://artifacts.apis.io/cataas/rules/cataas-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/cataas-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/cataas/vocabulary/cataas-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/cataas-vocabulary.yaml
- group: design
  href: https://artifacts.apis.io/cataas/json-ld/cataas-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/cataas-context.jsonld
created: '2026-05-28'
description: Cataas (Cat as a Service) is a free, open-source REST API that returns random cat images and GIFs with optional tags, filters, sizing, and text overlays. The service is widely embedded in tutorials, demos, README files, and chat applications as a friction-free image source. The canonical implementation lives at github.com/cataas/cataas and runs at cataas.com.
examples:
- key_count: 9
  name: Cat Example
  slug: cat-example
- key_count: 1
  name: Count Response Example
  slug: count-response-example
- key_count: 1
  name: Edit Cat Request Example
  slug: edit-cat-request-example
- key_count: 2
  name: Upload Cat Request Example
  slug: upload-cat-request-example
features:
- description: GET /cat returns a random cat image (JPEG, PNG, or GIF).
  name: Random Cat Image
- description: GET /cat/{tag} returns a random cat matching one or more comma-separated tags.
  name: Tagged Cat Retrieval
- description: GET /cat/gif returns a random animated cat.
  name: Animated GIFs
- description: GET /cat/says/{text} renders user-supplied text on top of a random cat with configurable font size, color, and background.
  name: Text Overlay
- description: filter=blur|mono|negate|custom with per-channel and per-property tuning (brightness, hue, saturation, RGB).
  name: Image Filters
- description: type, width, height, fit, and position query parameters resize and crop the returned image.
  name: Sizing and Cropping
- description: /api/cats, /api/tags, /api/count expose the catalog programmatically.
  name: JSON Catalog API
- description: json=true returns a metadata document instead of binary; html=true returns an embedding wrapper page.
  name: Content Negotiation
- description: All read endpoints are public and require no API key.
  name: Free and Unauthenticated
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cataas.png
integrations:
- description: Official slack-command repo wires /cat into Slack workspaces.
  name: Slack
- description: Official discord-bot repo provides a Cataas Discord integration.
  name: Discord
- description: Community MCP server (pipeworx-io/mcp-cataas) wraps the API for use by Claude and other MCP clients.
  name: Pipeworx MCP Gateway
- description: Listed in the public-apis/public-apis Animals category.
  name: Public APIs Catalog
json_schemas:
- name: Cat
  property_count: 9
  slug: cat
- name: CountResponse
  property_count: 1
  slug: count-response
- name: EditCatRequest
  property_count: 1
  slug: edit-cat-request
- name: UploadCatRequest
  property_count: 2
  slug: upload-cat-request
json_structures:
- name: Cat Structure
  property_count: 9
  slug: cat-structure
- name: Count Response Structure
  property_count: 1
  slug: count-response-structure
- name: Edit Cat Request Structure
  property_count: 1
  slug: edit-cat-request-structure
- name: Upload Cat Request Structure
  property_count: 2
  slug: upload-cat-request-structure
jsonld:
- class_count: 4
  name: Cataas Context
  property_count: 11
  slug: cataas-context
layout: provider
modified: '2026-05-30'
name: Cataas
nav: Providers
network: true
overview: 'Cataas is listed with 4 APIs on the [APIs.io](https://apis.io/) network, including Admin API, Catalog API, Cats API, and 1 more. Tagged areas include Animals, Cats, Image, Open Source, and Public APIs.


  The Cataas catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Cataas'' developer surface includes authentication, tooling, and 13 more developer resources.'
random_paper: 21
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Cataas — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: cataas-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: Cataas API Rules
  rule_count: 40
  severity_counts:
    error: 12
    hint: 0
    info: 4
    warn: 24
  slug: cataas-spectral-rules
score:
  band: emerging
  composite: 24.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.57
      facet: regulatory
      mean: 15.1
      score: 11.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 25.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.44
  coverage:
    artifact_dirs: 15
    catalog_earned: 61.0
    catalog_earned_first_party: 0.0
    catalog_gap: 54.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 27.3
    contract_quality: 32.5
    developer_ergonomics: 37.2
    discoverability: 62.5
    operational_transparency: 4.8
  previous_composite: 24.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 5
      marker_coverage: 100.0
      total: 5
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/cataas/cataas-2026-06-20T174040.png
security:
- kind: authentication
  name: Cataas Authentication
  slug: cataas-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Cataas Domain Security
  slug: cataas-domain-security
  summary_line: TLSv1.3 · DMARC
slug: cataas
solutions:
- description: Run your own Cataas instance from cataas/cataas (Node.js + MongoDB + sharp) to power internal demos or branded image services.
  name: Self-Hosted Catalog
tags:
- Animals
- Cats
- Image
- Open Source
- Public APIs
use_cases:
- description: Embed live cat images in API tutorials, learn-to-code lessons, and conference demos.
  name: Tutorials and Demos
- description: Decorate open-source READMEs and personal sites with rotating cat imagery.
  name: README Decoration
- description: Slack, Discord, and Teams bots fetch random cats on demand via /cat or /cat/says.
  name: Chat Bots and Slash Commands
- description: Stand in for a real image-CDN-backed API while prototyping front-end layouts.
  name: Mocking Image-Heavy APIs
- description: Exercise resize, format-conversion, and filtering pipelines with predictable image input.
  name: Image Pipeline Testing
website: https://cataas.com/
---
