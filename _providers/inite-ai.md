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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: deployed
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 63.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 56
  human_in_the_loop: 4
  name: inite-ai Agentic Access
  operation_count: 114
  slug: inite-ai-agentic-access
  summary_line: 114 operations · 56 acting · 4 human-in-the-loop
api_count: 2
apis:
- baseURL: https://inite.ai
  baseurl_source: declared
  description: The agent API from inite-ai — 3 operation(s) for agent.
  name: inite-ai Agent API
  phrasing_intents:
  - id: callMcp
    intent: Call the Model Context Protocol endpoint
    question: How do I send a JSON-RPC request to the portal, analyzer or atlas rails?
  - id: callMcpRail
    intent: Call one rail of the Model Context Protocol
    question: Can I limit an MCP call to just one rail?
  - id: callA2a
    intent: Send an Agent2Agent message
    question: How do agents send messages to each other over A2A?
  phrasing_ops: 3
  slug: inite-ai-agent-api
- baseURL: https://inite.ai
  baseurl_source: declared
  conformant_ops: 0
  description: The atlas API from inite-ai — 4 operation(s) for atlas.
  name: inite-ai Atlas API
  phrasing_intents:
  - id: searchAtlas
    intent: Search the AI tool catalogue
    question: Which AI tools exist for transcription?
  - id: getAtlasTool
    intent: Get one AI tool's record
    question: What does a specific AI tool do and how much does it cost?
  - id: compareVerifiedPlans
    intent: Compare tool prices from verified plans
    question: What is the cheapest plan for each of several tools?
  - id: getLiveDataset
    intent: Get a published Live Data comparison
    question: What does a published Live Data comparison table contain?
  phrasing_ops: 4
  slug: inite-ai-atlas-api
- baseURL: https://brain.inite.ai
  baseurl_source: declared
  description: 'Belief-level reads over the semantic_belief substrate: what the brain currently holds about a free-text (subject, field) key, with its supersede chain and inline scene provenance. Read-only — the scen'
  name: inite-ai Beliefs API
  phrasing_intents:
  - id: listBeliefs
    intent: List beliefs by subject or field
    question: What beliefs does the brain hold about a given subject?
  - id: getBelief
    intent: Read one belief revision
    question: How do I read a single belief revision by id?
  phrasing_ops: 2
  slug: inite-ai-beliefs-api
- baseURL: https://brain.inite.ai
  baseurl_source: declared
  description: 'The document pipeline: Source → Indexer → Candidates → Brain. Dark behind DOCUMENT_INGEST_ENABLED (default off).'
  name: inite-ai Documents API
  phrasing_intents:
  - id: getDocument
    intent: Read a document and its indexer runs
    question: How do I see the header and indexer runs of a document?
  - id: listDocumentCandidates
    intent: List a document's staged extraction candidates
    question: Which extraction candidates were staged against a document?
  - id: ingestDocument
    intent: Ingest a normalized document into the brain
    question: How do I store a normalized document and run its indexers?
  phrasing_ops: 3
  slug: inite-ai-documents-api
- baseURL: https://brain.inite.ai
  baseurl_source: declared
  description: 'Tenant-level pack management: install, list, eval, uninstall (scope `brain:admin`).'
  name: inite-ai Domain Packs API
  phrasing_intents:
  - id: listDomainPacks
    intent: List installed and available domain packs
    question: Which domain packs are installed in my tenant?
  - id: installDomainPack
    intent: Install a custom domain pack
    question: How do I install a custom domain pack from a manifest?
  - id: installDomainPackFromRegistry
    intent: Install a pack from the global registry
    question: How do I install a pack from the domain pack registry?
  - id: uninstallDomainPack
    intent: Uninstall a domain pack
    question: How do I uninstall a domain pack from my tenant?
  - id: evalDomainPack
    intent: Evaluate a domain pack's extraction
    question: How do I check that a domain pack still extracts correctly?
  phrasing_ops: 5
  slug: inite-ai-domain-packs-api
- baseURL: https://brain.inite.ai
  baseurl_source: declared
  description: 'The entity read surface (scope `brain:read`): typeahead, profile, bitemporal timeline and typed connections. The GDPR cascade on the same controller is an operator action and lives on the admin surfac'
  name: inite-ai Entities API
  phrasing_intents:
  - id: autocompleteEntities
    intent: Suggest entity names
    question: How do I get entity name suggestions as I type?
  - id: getEntityProfile
    intent: Get an entity's profile and facts
    question: What facts does the brain currently hold about an entity?
  - id: getEntityConnections
    intent: List an entity's typed edges
    question: Which entities are connected to a given entity by a specific edge type?
  - id: getEntityTimeline
    intent: Sweep an entity's memory over time
    question: When did the brain learn and unlearn facts about an entity?
  phrasing_ops: 4
  slug: inite-ai-entities-api
- baseURL: https://brain.inite.ai
  baseurl_source: declared
  description: 'The raw-substrate driver: verbatim pre-extraction dialogue turns (L0) as a contract — keyset reads, NDJSON export, and signed new-episode webhooks — so any consumer can build its own projection withou'
  name: inite-ai Episodes API
  phrasing_intents:
  - id: listEpisodes
    intent: List episode turns
    question: Can I read the raw dialogue turns for a conversation?
  - id: exportEpisodes
    intent: Stream episode turns as NDJSON
    question: Can I export episode turns as newline-delimited JSON?
  - id: listEpisodeSubscriptions
    intent: List episode webhook endpoints
    question: Which webhook endpoints are subscribed to new episode pushes?
  - id: createEpisodeSubscription
    intent: Subscribe a URL to new episodes
    question: How do I get new episode pushes sent to my URL?
  - id: deleteEpisodeSubscription
    intent: Unsubscribe an episode webhook endpoint
    question: Can I stop receiving episode pushes to a URL?
  phrasing_ops: 5
  slug: inite-ai-episodes-api
- baseURL: https://brain.inite.ai
  baseurl_source: declared
  description: 'The multimodal evidence substrate, both directions. IN: the metadata-only ingest surface — register asset headers + citation-target fragments (originUri required, storageRef rejected, no bytes — the M'
  name: inite-ai Evidence API
  phrasing_intents:
  - id: streamEvidenceFragment
    intent: Stream a fragment's evidence bytes
    question: How do I stream the original bytes of a fragment of an evidence asset?
  - id: mintEvidenceFragmentUrl
    intent: Mint a short-lived URL to read an evidence fragment
    question: How do I get a signed link to download one fragment's bytes?
  - id: revokeEvidenceGrant
    intent: Revoke an evidence access grant
    question: How do I revoke someone's access to an evidence asset?
  - id: redeemEvidenceUrl
    intent: Redeem a signed evidence URL
    question: How do I download evidence bytes using a signed URL token?
  - id: listEvidenceGrants
    intent: List live owners of an evidence asset
    question: Who currently owns an evidence asset?
  - id: grantEvidenceAccess
    intent: Grant a principal access to an evidence asset
    question: How do I give a user or pack access to an evidence asset?
  - id: streamEvidenceAsset
    intent: Stream an evidence asset's original bytes
    question: How do I stream the original bytes of an evidence asset?
  - id: mintEvidenceAssetUrl
    intent: Mint a short-lived URL to read an evidence asset
    question: Can I get a temporary signed link for one whole evidence asset?
  phrasing_ops: 10
  slug: inite-ai-evidence-api
- baseURL: https://brain.inite.ai
  baseurl_source: declared
  description: 'Fact-level reads: one fact by id and its grounding episodes — provenance-first memory ("show me why I remember this"). Flag: FACTS_API_ENABLED (off → 404); fact retraction stays flag-independent.'
  name: inite-ai Facts API
  phrasing_intents:
  - id: getFact
    intent: Read a fact
    question: What does a particular fact record contain?
  - id: getFactProvenance
    intent: Read a fact's grounding episodes
    question: Which source episodes back up a given fact?
  - id: retractFact
    intent: Retract a fact
    question: How do I remove a fact from the knowledge base?
  phrasing_ops: 3
  slug: inite-ai-facts-api
- baseURL: https://brain.inite.ai
  baseurl_source: declared
  description: Read-only operator view (scope `brain:admin`) over the tenant’s installed indexers and their run health. Dark behind INDEXER_OPERATOR_VIEW_ENABLED (default off).
  name: inite-ai Indexer operations API
  phrasing_intents:
  - id: listIndexerOperatorView
    intent: List installed indexers and their health
    question: Which indexers are installed on my tenant and how healthy are they?
  - id: listIndexerRuns
    intent: List recent runs of one indexer
    question: What did a specific indexer run recently, and how many candidates did each run stage?
  phrasing_ops: 2
  slug: inite-ai-indexer-operations-api
- baseURL: https://brain.inite.ai
  baseurl_source: declared
  description: 'The external-indexer protocol (scope `indexer:write`): poll → claim → read content → submit candidates / fail. See docs/indexer-protocol.md.'
  name: inite-ai Indexer work API
  phrasing_intents:
  - id: submitDocumentCandidates
    intent: Submit an external indexer's candidate batch
    question: How does an external indexer send its reading of a stored document back to the Brain?
  - id: listIndexerWork
    intent: Poll for pending external indexer work
    question: Which external indexer runs are waiting for me to claim?
  - id: claimIndexerWork
    intent: Claim an external indexer work item
    question: How do I claim a pending indexer run so I can process its document?
  - id: getIndexerWorkContent
    intent: Read the content of a claimed indexer document
    question: How do I read the stored chunks of a document I claimed for indexing?
  - id: failIndexerWork
    intent: Release or permanently fail an indexer claim
    question: How do I release a claimed indexer run back to pending?
  - id: heartbeatIndexerWork
    intent: Renew an indexer claim lease
    question: How do I keep an indexer claim alive while I work on it?
  phrasing_ops: 6
  slug: inite-ai-indexer-work-api
- baseURL: https://brain.inite.ai
  baseurl_source: declared
  description: 'Writing memory: the declared-fact path (scope `brain:write`). Every write goes through bitemporal conflict resolution, so the response reports a decision, not an acknowledgement.'
  name: inite-ai Ingest API
  phrasing_intents:
  - id: ingestFact
    intent: Record a structured fact
    question: How do I record a fact like 'Apple is headquartered in Cupertino'?
  - id: ingestMention
    intent: Extract facts from free text
    question: Can I feed a chat turn or email into the brain and have it extract facts?
  phrasing_ops: 2
  slug: inite-ai-ingest-api
- baseURL: https://brain.inite.ai
  baseurl_source: declared
  description: 'Self-serve credentials: issue, list and revoke API keys brain verifies itself. Bounded by the calling credential — a key is never wider than its issuer — and available identically on the hosted servic'
  name: inite-ai Keys API
  phrasing_intents:
  - id: listApiKeys
    intent: List API keys I can see
    question: Which API keys can my credential see?
  - id: issueApiKey
    intent: Issue an API key
    question: How do I mint a new API key for a user?
  - id: revokeApiKey
    intent: Revoke an API key
    question: How do I stop an API key from authenticating?
  phrasing_ops: 3
  slug: inite-ai-keys-api
- baseURL: https://brain.inite.ai
  baseurl_source: declared
  description: 'Featured curation (scope `registry:curate`), pack pricing + publisher profiles (scope `registry:publish`) and the paid-pack checkout (scope `brain:admin`). State is instance-local — never part of the '
  name: inite-ai Marketplace API
  phrasing_intents:
  - id: createRegistryPackCheckout
    intent: Start a hosted checkout for a paid pack
    question: How do I send a buyer to pay for a paid pack?
  - id: featureRegistryPack
    intent: Feature a pack in the catalogue
    question: How do I put a pack at the top of the catalogue listing?
  - id: clearRegistryPackPricing
    intent: Make a pack free again
    question: How do I stop charging for a pack I priced?
  - id: setRegistryPackPricing
    intent: Price a pack
    question: How do I mark a pack as paid?
  - id: unfeatureRegistryPack
    intent: Remove a pack from the featured section
    question: How do I take a featured pack off the top of the catalogue?
  - id: upsertRegistryPublisherProfile
    intent: Write a publisher's public profile
    question: How do I add a bio and contact email to a publisher's profile?
  phrasing_ops: 6
  slug: inite-ai-marketplace-api
- baseURL: https://brain.inite.ai
  baseurl_source: declared
  description: File-shaped memory — the storage behind Anthropic’s memory tool (`memory_20250818`). A model’s own notes, kept in the tenant’s database behind the same fences as every other memory rather than in a di
  name: inite-ai Memory files API
  phrasing_intents:
  - id: writeMemoryFile
    intent: Store a file in a user's memory
    question: How do I save a file into a user's memory?
  - id: deleteMemoryFile
    intent: Delete a memory file or directory
    question: How do I delete a file from a user's memory?
  - id: listMemoryFiles
    intent: List memory files under a prefix
    question: Which files are stored under a given memory prefix?
  - id: readMemoryFile
    intent: Read a memory file
    question: How do I read a file from a user's memory?
  - id: renameMemoryFile
    intent: Move a memory file
    question: How do I move a file in a user's memory?
  phrasing_ops: 5
  slug: inite-ai-memory-files-api
- baseURL: https://brain.inite.ai
  baseurl_source: declared
  description: 'Derived surfaces as first-class records: lifecycle status, watermark, builder identity, and rebuild as the public verb. Flag: PROJECTIONS_API_ENABLED (off → 404).'
  name: inite-ai Projections API
  phrasing_intents:
  - id: listProjections
    intent: List derived surfaces and the live read pin
    question: Which derived surfaces are built and what is the live read pin?
  - id: rebuildProjection
    intent: Rebuild a derived surface
    question: How do I rebuild the facts projection?
  phrasing_ops: 2
  slug: inite-ai-projections-api
- baseURL: https://inite.ai
  baseurl_source: declared
  conformant_ops: 0
  description: The public API from inite-ai — 2 operation(s) for public.
  name: inite-ai Public API
  phrasing_intents:
  - id: getCompanyData
    intent: Get structured company data
    question: What does INITE sell and at what price?
  - id: getVisibilityBadge
    intent: Get the AI visibility badge
    question: How do I show my AI audit score on my site?
  phrasing_ops: 2
  slug: inite-ai-public-api
- baseURL: https://brain.inite.ai
  baseurl_source: declared
  description: Discovery reads over the global Domain Pack registry (shared across all tenants).
  name: inite-ai Registry API
  phrasing_intents:
  - id: listRegistryPacks
    intent: Browse the global Domain Pack catalogue
    question: Which Domain Packs are published in the registry?
  - id: getRegistryPackVersions
    intent: List a pack's published version history
    question: What versions of a Domain Pack have been published?
  - id: getRegistryPackManifest
    intent: Get a pack's full manifest
    question: What does a specific version of a Domain Pack contain?
  - id: getRegistryPublisher
    intent: View a registry publisher's profile
    question: What does a Domain Pack publisher's profile say?
  phrasing_ops: 4
  slug: inite-ai-registry-api
- baseURL: https://brain.inite.ai
  baseurl_source: declared
  description: Publisher-facing writes to the global registry (scope `registry:publish`).
  name: inite-ai Registry publishing API
  phrasing_intents:
  - id: publishRegistryPack
    intent: Publish a pack version to the registry
    question: How do I publish a new version of a registry pack?
  - id: unyankRegistryPack
    intent: Restore a yanked registry pack version
    question: How do I make a yanked pack version installable again?
  - id: yankRegistryPack
    intent: Yank a registry pack version
    question: How do I stop people installing a registry pack version?
  phrasing_ops: 3
  slug: inite-ai-registry-publishing-api
- baseURL: https://brain.inite.ai
  baseurl_source: declared
  description: 'Scene-level reads over the memory_episode substrate: coherent multi-turn groupings of raw turns — what happened, together, when — with their member episodes, backlinks, state deltas and memory value. '
  name: inite-ai Scenes API
  phrasing_intents:
  - id: listScenes
    intent: List memory scenes
    question: What happened in my conversations, grouped into scenes?
  - id: getScene
    intent: Read one scene
    question: What does a single scene record contain?
  phrasing_ops: 2
  slug: inite-ai-scenes-api
- baseURL: https://brain.inite.ai
  baseurl_source: declared
  description: 'Reading memory (scope `brain:read`): hybrid search, chained multi-hop search, and cited synthesis over the same retrieval stack. All three share the per-credential `expensive` throttle bucket (10 req/'
  name: inite-ai Search API
  phrasing_intents:
  - id: searchKnowledge
    intent: Search the knowledge graph for facts
    question: How do I find facts in the knowledge graph that match a question?
  - id: searchMultiHop
    intent: Answer questions that chain facts across hops
    question: How do I answer a question that joins evidence from several facts?
  - id: synthesizeAnswer
    intent: Answer a question from memory with citations
    question: How do I get a verified answer to a question from my memory?
  phrasing_ops: 3
  slug: inite-ai-search-api
- baseURL: https://brain.inite.ai
  baseurl_source: declared
  description: 'Where brain READS raw evidence from (scope `brain:admin`): connections that instantiate a pack’s declared `sources` entry, the per-connection catalogue of external items, and the sync engine. Flag: `S'
  name: inite-ai Source Plane API
  phrasing_intents:
  - id: listSourceConnections
    intent: List a tenant's source connections
    question: Which raw data sources has my tenant connected?
  - id: createSourceConnection
    intent: Connect a pack's declared source
    question: How do I connect a new raw data source to my tenant?
  - id: listSourceAgents
    intent: List agents that checked in
    question: Which local agents has my tenant heard from?
  - id: assistSourceMapping
    intent: Propose a records mapping from an OpenAPI doc
    question: Can I get a proposed rest_records mapping for a backend without a connector?
  - id: browseSourceFolders
    intent: Browse a tenant's source folders
    question: How do I browse the raw evidence folders on my tenant's host?
  - id: listSourceCatalog
    intent: List connectable sources
    question: What sources can my tenant connect here?
  - id: listSourceOAuthGrants
    intent: List connected accounts
    question: Which cloud accounts are connected to my tenant?
  - id: revokeSourceOAuthGrant
    intent: Disconnect a connected account
    question: How do I disconnect a cloud account from my tenant?
  phrasing_ops: 32
  slug: inite-ai-source-plane-api
- baseURL: https://brain.inite.ai
  baseurl_source: declared
  description: 'Read-only trust inputs (scope `brain:read`): declared source identity ⋈ learned reputation. Public projection — operator annotations (owner/note) stay on the admin surface.'
  name: inite-ai Sources API
  phrasing_intents:
  - id: listSources
    intent: List source reputations and trust scores
    question: Which fact sources does the brain trust most?
  - id: getSourceReputation
    intent: Get one source's trust history
    question: How has a specific source's reputation changed over time?
  phrasing_ops: 2
  slug: inite-ai-sources-api
- baseURL: https://brain.inite.ai
  baseurl_source: declared
  description: 'Per-user surfaces: the rolling user profile assembled from user-scoped memory. Flag: USER_PROFILE_API_ENABLED (off → 404).'
  name: inite-ai Users API
  phrasing_intents:
  - id: getUserProfile
    intent: Get a user's profile facts
    question: What does the platform know about a user right now?
  phrasing_ops: 1
  slug: inite-ai-users-api
artifact_total: 42
asyncapis:
- description: ''
  name: Inite Ai Webhooks
  slug: inite-ai-webhooks
common:
- group: other
  href: https://artifacts.apis.io/inite-ai/capabilities/inite-ai-capability-edges.yml
  title: inite-ai Business Capability Map
  type: CapabilityMap
  url: capabilities/inite-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/inite-ai/agentic-access/inite-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/inite-ai-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/inite-ai/rules/inite-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/inite-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/inite-ai/json-ld/inite-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/inite-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/inite-ai/vocabulary/inite-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/inite-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/inite-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/inite-ai/asyncapi/inite-ai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/inite-ai-webhooks.yml
- group: design
  href: https://artifacts.apis.io/inite-ai/data-model/inite-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/inite-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/inite-ai/errors/inite-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/inite-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/inite-ai/conformance/inite-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/inite-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/inite-ai/llms/inite-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/inite-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/inite-ai/a2a/inite-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/inite-ai-a2a.yml
- group: agent
  href: https://artifacts.apis.io/inite-ai/mcp/inite-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/inite-ai-mcp.yml
- group: auth
  href: https://artifacts.apis.io/inite-ai/well-known/inite-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/inite-ai-security.txt
- group: auth
  href: https://artifacts.apis.io/inite-ai/well-known/inite-ai-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/inite-ai-dev-security.txt
- group: auth
  href: https://artifacts.apis.io/inite-ai/well-known/inite-ai-blog-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/inite-ai-blog-security.txt
- group: auth
  href: https://artifacts.apis.io/inite-ai/well-known/inite-ai-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/inite-ai-app-security.txt
- group: auth
  href: https://artifacts.apis.io/inite-ai/well-known/inite-ai-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/inite-ai-api-security.txt
- group: agent
  href: https://artifacts.apis.io/inite-ai/well-known/inite-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/inite-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/inite-ai/hosts/inite-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/inite-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/inite-ai/vendors/inite-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/inite-ai-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://inite.ai/en/news
- group: auth
  href: https://artifacts.apis.io/inite-ai/authentication/inite-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/inite-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/inite-ai/security/inite-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/inite-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/inite-ai/security/inite-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/inite-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://inite.ai/
- group: company
  title: ''
  type: Blog
  url: https://blog.inite.ai/en
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.inite.ai/en
- group: docs
  title: ''
  type: Documentation
  url: https://dev.inite.ai/en
- group: docs
  title: ''
  type: APIReference
  url: https://dev.inite.ai/en
- group: commercial
  title: ''
  type: Pricing
  url: https://inite.ai/en/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://inite.ai/en/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://inite.ai/en/terms
- group: operate
  title: ''
  type: Support
  url: https://inite.ai/en/atlas/category/support
- group: auth
  title: ''
  type: Security
  url: https://inite.ai/en/atlas/category/security
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/inite-ai
- group: start
  title: ''
  type: Login
  url: https://app.inite.ai/
- group: commercial
  href: https://artifacts.apis.io/inite-ai/terms/inite-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/inite-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/inite-ai/privacy/inite-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/inite-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/inite-ai/eligibility/inite-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/inite-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/inite-ai/ai-preferences/inite-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/inite-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/inite-ai/data-license/inite-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/inite-ai-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/inite-ai/inite-brain-service
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/inite-ai/inite-billing-service
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/inite-ai/inite-triad
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/inite-ai/inite-auth-service
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/inite-ai/inite-visibility
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/inite-ai/inite-diagnostic
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/inite-ai/ideaudit-mcp
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/inite-ai/inite-club-mcp
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://inite.ai/.well-known/agent-skills/index.json
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://inite.ai/.well-known/openapi.json
  - status: null
    url: https://inite.ai/api/mcp
  - status: null
    url: https://api.inite.ai/.well-known/openapi.json
  - status: null
    url: https://app.inite.ai/.well-known/openapi.json
  - status: 401
    url: https://billing.inite.ai/mcp
  - status: 200
    url: https://inite.ai/
  reason: partner-login
  state: gated
created: '2026-10-29'
description: INITE provides AI automation platform for mid‑size companies (10‑200 employees) to design, implement, and monitor AI‑driven workflows. It deploys 1‑3 AI workflows in 2‑4 weeks, then hands them to your team, offering a 15‑minute self‑check to model ROI before building. The service helps businesses turn chaos into profit with rapid AI integration and measurable outcomes.
image: https://inite.ai/api/og?locale=en&title=Turn+chaos+into+profit+with+AI+automation&subtitle=Diagnostic+%E2%86%92+ROI+plan+%E2%86%92+implementation+in+2-4+weeks.&kicker=INITE+%2F+PROTOCOL&mode=brand
jsonld:
- class_count: 120
  name: Inite Ai Context
  property_count: 342
  slug: inite-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at inite.ai.
  name: inite-ai MCP Server
  slug: inite-ai-mcp-yml
modified: '2026-10-29'
name: inite-ai
nav: Providers
network: true
overview: 'inite-ai publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 24 APIs, including Agent API, Atlas API, Beliefs API, and 21 more. Tagged areas include Company, Artificial Intelligence, Automation, Software-as-a-Service, and Workflows.


  The inite-ai catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  inite-ai''s developer surface includes authentication, engineering blog, documentation, API reference, pricing, support, and 45 more developer resources.'
random_paper: 24
rules:
- authorship: generated
  effective_rule_count: 59
  extends:
  - spectral:oas
  name: inite-ai API Rules
  rule_count: 18
  severity_counts:
    error: 12
    hint: 0
    info: 3
    warn: 3
  slug: inite-ai-rules
score:
  band: strong
  composite: 62.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.06
      facet: regulatory
      mean: 15.1
      score: 28.8
      weight: 0.15
    - against: peer mean
      contribution: 9.29
      facet: upsert
      mean: 7.06
      score: 100.0
      weight: 0.1
    base: 51.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.64
  coverage:
    artifact_dirs: 34
    catalog_earned: 53.8
    catalog_earned_first_party: 0.0
    catalog_gap: 61.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 67.5
    developer_ergonomics: 50.5
    discoverability: 86.7
    operational_transparency: 21.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 62.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 24
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 100.0
screenshot: https://apis.io/screenshots/inite-ai/inite-ai-2026-11-03T133811.png
security:
- kind: authentication
  name: inite-ai Authentication
  slug: inite-ai-authentication
  summary_line: http/openIdConnect · 2 schemes
- kind: domain-security
  name: inite-ai Domain Security
  slug: inite-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: inite-ai Vulnerability Disclosure
  slug: inite-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 10
skills:
- name: call-a2a
  slug: call-a2a
  url: https://artifacts.apis.io/inite-ai/skills/call-a2a.md
- name: call-mcp-rail
  slug: call-mcp-rail
  url: https://artifacts.apis.io/inite-ai/skills/call-mcp-rail.md
- name: call-mcp
  slug: call-mcp
  url: https://artifacts.apis.io/inite-ai/skills/call-mcp.md
- name: call-a2a
  slug: callA2a
  url: https://artifacts.apis.io/inite-ai/skills/callA2a.md
- name: compare-verified-plans
  slug: compare-verified-plans
  url: https://artifacts.apis.io/inite-ai/skills/compare-verified-plans.md
- name: get-atlas-tool
  slug: get-atlas-tool
  url: https://artifacts.apis.io/inite-ai/skills/get-atlas-tool.md
- name: get-company-data
  slug: get-company-data
  url: https://artifacts.apis.io/inite-ai/skills/get-company-data.md
- name: get-live-dataset
  slug: get-live-dataset
  url: https://artifacts.apis.io/inite-ai/skills/get-live-dataset.md
- name: get-visibility-badge
  slug: get-visibility-badge
  url: https://artifacts.apis.io/inite-ai/skills/get-visibility-badge.md
- name: search-atlas
  slug: search-atlas
  url: https://artifacts.apis.io/inite-ai/skills/search-atlas.md
slug: inite-ai
tags:
- Company
- Artificial Intelligence
- Automation
- Software-as-a-Service
- Workflows
- Mid-size
website: https://inite.ai/
---
